/**
 * Constructs a ball in (a truncated subgraph of) the Pachner graph.
 *
 * Adapted from Regina's retriangulation code.
 **/

#include <chrono>
#include <condition_variable>
#include <iostream>
#include <string>
#include "triangulation/dim3.h"

using regina::Edge;
using regina::Triangulation;

/**
 * Tracks essential data about an isomorphism signature that is currently in
 * the frontier of a Pachner graph search.
 */
struct FrontierSigData {
    size_t distance;
        /* Distance from starting triangulation. */
    size_t visitsFromNeighbours = 0;
        /* Number of neighbours which have visited. */
    size_t numNeighbours = 0;
        /* The total number of neighbours.

           This should be positive. The initial value of 0 indicates that the
           actual value is unknown. */
};  // struct FrontierSigData

/**
 * The frontier of a search in the Pachner graph.
 *
 * In detail, the frontier includes any triangulation which could possibly be
 * reached by propagating from some triangulation in the queue.
 *
 * This class stores (1st-generation isomorphism signatures of) the
 * triangulations that lie in the frontier, together with their distances
 * from the starting triangulation.
 */
class PachnerSearchFrontier :
    private std::map<std::string, FrontierSigData> {
    private:
        using std::map<std::string, FrontierSigData>::emplace;
        using std::map<std::string, FrontierSigData>::end;
        using std::map<std::string, FrontierSigData>::erase;
        using std::map<std::string, FrontierSigData>::find;

    public:
        using iterator = std::map<std::string, FrontierSigData>::iterator;

        std::pair<iterator, bool> insertStart(const std::string& sig) {
            return emplace( sig, FrontierSigData(0) );
        }

        /**
         * Inserts the isomorphism signature `sig`, which has been derived by
         * propagating from the given `source` signature, into this frontier.
         *
         * If `sig` is already present, then this routine will also
         * automatically update the number of visits to `sig` from its
         * neighbours. Moreover, if `sig` has already been visited by all of
         * its neighbours, then this routine will automatically remove `sig`
         * from this frontier; in this case, the first item of the returned
         * pair will be a past-the-end iterator of this frontier.
         *
         * \note This routine is not thread-safe. Calling threads are
         * therefore responsible for ensuring that they have exclusive access
         * to this frontier before calling this routine.
         */
        std::pair<iterator, bool> insertDerived(
                const std::string& sig, const std::string& source ) {
            auto sourceIt = find(source);
            std::pair<iterator, bool> result = emplace( sig,
                    FrontierSigData(1 + sourceIt->second.distance) );

            // Record the fact that `sig` has just been visited by one of its
            // neighbours. If this was the last neighbour to visit, then
            // `sig` is no longer part of the frontier.
            FrontierSigData data = result.first->second;
            ++data.visitsFromNeighbours;
            if (data.visitsFromNeighbours == data.numNeighbours) {
                erase(result.first);
                return {end(), result.second};
            }
            return result;
        }

        //TODO Routine for updating numNeighbours of a source signature after
        //  we have finished propagating. This routine needs to check whether
        //  we need to remove the source from the frontier.

        static const std::string& sigAt(iterator it) {
            return it->first;
        }

        static const size_t distanceAt(iterator it) {
            return it->second.distance;
        }
};  // class PachnerSearchFrontier

/**
 * Provides a multithreaded implementation for a search in the Pachner graph.
 *
 * The search terminates early if it encounters a triangulation with strictly
 * fewer tetrahedra than the starting triangulation. Otherwise, it
 * progressively searches a ball of increasing radius in a finite subgraph of
 * the Pachner graph given by truncating everything above a certain height.
 */
class PachnerSearcher {
    private:
        /**
         * The priority function used to choose which triangulation to
         * process next.
         *
         * Currently, this prioritises triangulations with lower distance.
         */
        static bool lowerPriority(
                PachnerSearchFrontier::iterator a,
                PachnerSearchFrontier::iterator b ) {
            // Recall that std::priority_queue prioritises items that are
            // _later_ in the ordering. Hence, we have lower priority if the
            // distance is bigger.
            return ( PachnerSearchFrontier::distanceAt(a) >
                    PachnerSearchFrontier::distanceAt(b) );
        }

    public:
        class Lock : public std::unique_lock<std::mutex> {
            public:
                Lock(PachnerSearcher& self) :
                    std::unique_lock<std::mutex>(self.mutex_) {
                }
        };

    private:
        // Members for managing the search.
        const size_t maxSize_;
        PachnerSearchFrontier frontier_;
        std::priority_queue<typename PachnerSearchFrontier::iterator,
            std::vector<typename PachnerSearchFrontier::iterator>,
            decltype(&PachnerSearcher::lowerPriority)>
                queue_;

        // Members for managing multithreading.
        unsigned nRunning_;
        std::mutex mutex_;
        std::condition_variable cond_;
        bool done_;

        /**
         * \note This propagation is run outside the mutex.
         */
        void propagateFrom(const std::string& sig) {
            //TODO
        }

    public:
        PachnerSearcher(size_t maxSize) :
            done_(false), maxSize_(maxSize), queue_(lowerPriority) {
        }

        // Make this class non-copyable.
        PachnerSearcher(const PachnerSearcher&) = delete;
        PachnerSearcher& operator = (
            const PachnerSearcher& ) = delete;

        /**
         * Sets up (the 1st-generation isomorphism signature of) the
         * triangulation from which our search will start.
         *
         * This should be called before any multithreading begins.
         */
        void seed(const std::string& initSig) {
            queue_.push( frontier_.insertStart(initSig).first );
        }

        /**
         * The main function for each worker thread.
         *
         * This should only be called by runPachnerSearch(), and this should
         * happen after seed() has been called.
         */
        void processQueue() {
            Lock lock(*this);
            while (true) {
                // Process the queue_ until either done_ is true, or there is
                // nothing left to process.
                while (! (done() || queue_.empty()) ) {
                    auto next = queue_.top();
                    queue_.pop();

                    // We can do our expensive propagation outside the mutex,
                    // since the C++ standard requires that insertion into a
                    // std::map does not invalidate iterators.
                    lock.unlock();
                    propagateFrom( PachnerSearchFrontier::sigAt(next) );
                    lock.lock();
                }

                // It looks like we're finished. Tell the other threads we're
                // done, and see if one of them gives us more work to do.
                if (notifyFinished(lock)) {
                    return;
                }
            }
        }

        /**
         * \pre The calling thread currently holds the lock on `mutex`.
         */
        bool done() const {
            return done_;
        }

        /**
         * \pre The calling thread currently holds the lock on `mutex`.
         */
        void setDone() {
            done_ = true;
        }

        void runPachnerSearch(int nThreads) {
            nRunning_ = nThreads;
            regina::FixedArray<std::thread> threads(nThreads);
            for (int i = 0; i < nThreads; ++i) {
                threads[i] = std::thread(
                        [this]() { processQueue(); } );
            }
            for (int i = 0; i < nThreads; ++i) {
                threads[i].join();
            }
        }

        /**
         * \pre The calling thread currently holds the lock on `mutex`.
         */
        void wakeAllThreads() {
            cond_.notify_all();
        }

        /**
         * \pre The calling thread currently holds the lock on `mutex`, via
         * the Lock object which is being passed.
         *
         * The lock will still be held on return, but it may be temporarily
         * released if the thread needs to wait on other threads to complete
         * some tasks.
         *
         * If this function returns \c true, it means it decremented
         * \a nRunning_, and it should not do any further work.
         *
         * If this function returns \c false, it means that some other thread
         * has given this thread more work to do.  In this case \a nRunning_
         * is unaltered, and this thread should continue processing the
         * work queue.
         */
        bool notifyFinished(Lock& lock) {
            if (--nRunning_ == 0) {
                // Everybody has finished.
                // Wake up the other threads so they can exit also.
                cond_.notify_all();
                return true;
            } else {
                // We have finished, but somebody else is still running.
                // It is possible (but not certain) that the queue will be
                // refilled from another thread and we will need to resume
                // processing.
                cond_.wait(lock);

                // We woke up for one of two reasons:
                // 1) nRunning = 0, which means we are done;
                // 2) nRunning > 0, and somebody pushed something new
                // onto the queue.
                if (nRunning_ == 0 || done_)
                    return true;
                else {
                    ++nRunning_;
                    return false;
                }
            }
        }
};  // class PachnerSearcher

/**
 * If possible, returns the triangulation obtained by performing the
 * requested pillow flip.
 *
 * If the requested move is not allowed, then this routine returns no value.
 *
 * Specifically, a pillow flip must be performed on an edge of degree 2. The
 * flip involves the two tetrahedra incident to the edge, together with a
 * third tetrahedron which is glued to one of the four faces opposite the
 * edge. The location of the third tetrahedron is specified by:
 * - `incidentTet`, which indicates which of the first two tetrahedra is
 *   glued to the third tetrahedron.
 * - `oppositeVert`, which indicates which vertex of the edge is opposite the
 *   third tetrahedron.
 *
 * The given triangulation `tri` will not be changed.
 *
 * \param tri the triangulation on which to perform the pillow flip.
 * \param edgeIndex the index of the edge about which to perform the pillow
 * flip.
 * \param incidentTet indicates the tetrahedron glued to the third
 * tetrahedron. This must be either 0 or 1.
 * \param oppositeVert indicates the vertex opposite the third tetrahedron.
 * This must be either 0 or 1.
 *
 * \return the new triangulation obtained by performing the requested pillow
 * flip, or no value if the move cannot be performed.
 */
std::optional<Triangulation<3>> withPillowFlip(
        const Triangulation<3>& tri, size_t edgeIndex,
        int incidentTet, int oppositeVert) {
    Edge<3>* edge = tri.edge(edgeIndex);
    if (edge->degree() != 2) {
        return {};
    }
    auto emb = edge->embedding(incidentTet);
    auto untouchedEmb = edge->embedding(1 - incidentTet);
    if (emb.tetrahedron() == untouchedEmb.tetrahedron()) {
        // Edge meets same tetrahedron twice.
        return {};
    }
    int faceNum = emb.vertices()[oppositeVert];
    auto otherTet = emb.tetrahedron()->adjacentTetrahedron(faceNum);
    if ( otherTet == emb.tetrahedron() ||
            otherTet == untouchedEmb.tetrahedron() ) {
        // Third tetrahedron coincides with one of the first two.
        return {};
    }

    // We have three distinct tetrahedra in the correct configuration, so we
    // can certainly perform the requested pillow flip. Here we realise it as
    // a composition of a 2-3 move followed by a 3-2 move.
    Triangulation<3> newTri(tri);
    auto newTet = newTri.tetrahedron( untouchedEmb.tetrahedron()->index() );
    bool success = newTri.pachner( newTri.triangle(
                emb.tetrahedron()->triangle(faceNum)->index() ) );
    assert(success);
    success = newTri.pachner( newTet->edge( untouchedEmb.edge() ) );
    assert(success);
    return newTri;
}

/**
 * If possible, returns the triangulation obtained by performing the
 * requested prism flip.
 *
 * If the requested move is not allowed, then this routine returns no value.
 *
 * In particular, a prism flip must be performed on an edge of degree 5
 * (among other conditions).
 *
 * The given triangulation `tri` will not be changed.
 *
 * \param tri the triangulation on which to perform the prism flip.
 * \param edgeIndex the index of the edge about which to perform the prism
 * flip.
 *
 * \return the new triangulation obtained by performing the requested prism
 * flip, or no value if the move cannot be performed.
 */
std::optional<Triangulation<3>> withPrismFlip(
        const Triangulation<3>& tri, size_t edgeIndex) {
    Edge<3>* edge = tri.edge(edgeIndex);
    if (edge->degree() != 5) {
        return {};
    }

    // The edge-degree should come from two tetrahedra which are incident
    // twice each, plus a third tetrahedron. The prism flip consists of a 2-3
    // move on the first two tetrahedra, followed by a 3-2 move on the edge.
    std::unordered_map<size_t, size_t> faceIncidences;
    std::unordered_map<size_t, size_t> oddTets;
    for (size_t embi = 0; embi < edge->degree(); ++embi) {
        const auto& emb = edge->embedding(embi);

        // Count the incidence of a face to the edge.
        size_t faceIndex = emb.tetrahedron()->triangle(
                emb.vertices()[3] )->index();
        faceIncidences[faceIndex]++;

        // Check tetrahedron incidence parity.
        size_t teti = emb.tetrahedron()->index();
        auto it = oddTets.find(teti);
        if (it == oddTets.end()) {
            oddTets[teti] = embi;
        } else {
            oddTets.erase(it);
        }
    }
    if (oddTets.size() != 1) {
        return {};
    }
    auto untouchedEmb = edge->embedding( oddTets.begin()->second );
    for (const auto& [faceIndex, incidenceCount] : faceIncidences) {
        if (incidenceCount != 2) {
            continue;
        }
        Triangulation<3> newTri(tri);
        auto newTet = newTri.tetrahedron(
                untouchedEmb.tetrahedron()->index() );
        if ( newTri.pachner( newTri.triangle(faceIndex) ) ) {
            if ( newTri.pachner( newTet->edge( untouchedEmb.edge() ) ) ) {
                return newTri;
            }
        }

        // If a prism flip is available, then the initial 2-3 move is
        // performed on the unique triangle incident to the edge exactly
        // twice. Hence, if we reach this point, then we know that no prism
        // flip is available.
        return {};
    }
    return {};
}

bool isSmaller(const Triangulation<3>& tri, size_t initSize) {
    return tri.size() < initSize;
}

int main(int argc, char* argv[]) {
    // We expect precisely the following arguments:
    //  (1) Iso sig
    //  (2) Height
    //  (3) Number of threads
    if (argc != 4) {
        std::cerr << "Program expects exactly 3 arguments: " <<
            "iso sig, height, and number of threads.\n";
        return 1;
    }
    Triangulation<3> tri;
    try {
        tri = Triangulation<3>::fromSig(argv[1]);
    } catch (const regina::InvalidArgument& ia) {
        std::cerr << ia.what() << "\n";
        return 1;
    }
    std::cout << "Triangulation size: " << tri.size() << "\n";
    int height, threads;
    try {
        height = std::stoi(argv[2]);
    } catch (const std::exception& e) {
        std::cerr << "Failed to convert height argument '" << argv[2] <<
            "' to int: " << e.what() << "\n";
        return 1;
    }
    std::cout << "Retriangulating up to height " << height << "\n";
    try {
        threads = std::stoi(argv[3]);
    } catch (const std::exception& e) {
        std::cerr << "Failed to convert threads argument '" << argv[3] <<
            "' to int: " << e.what() << "\n";
        return 1;
    }
    std::cout << "Number of threads: " << threads << "\n\n";

    // Retriangulate.
    auto start = std::chrono::steady_clock::now();
    bool foundSmaller = tri.retriangulate( height, threads,
            nullptr /* tracker */, isSmaller, tri.size() );
    auto end = std::chrono::steady_clock::now();
    std::chrono::duration<double> timeInSeconds = end - start;
    std::cout << "Time: " << timeInSeconds << "\n";
    if (foundSmaller) {
        std::cout << "Successfully simplified!\n";
    } else {
        std::cout << "Failed to simplify\n";
    }
    return 0;
}
