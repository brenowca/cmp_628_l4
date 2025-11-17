# List 4

For the runs with Fast Downward, set a time limit of 1 minute and a memory limit of 2 GB.
Using Linux, such limits can be set with ulimit -t 60 and ulimit -v 2000000, respectively.

## Exercise 2

(a) In the files fast-downward/src/search/planopt heuristics/projection.* you can find
an incomplete implementation of a class projecting a TNF task to a given pattern. Complete
the implementation by projecting the initial state, the goal state and the operators.
The example task from the lecture and two of its projections are implemented in the method
test projections. You can use them to test and debug your implementation by calling
Fast Downward as ./fast-downward.py --test-projections.
(b) In the files fast-downward/src/search/planopt heuristics/pdb.* you can find an in-
complete implementation of a pattern database. Complete the implementation by compu-
ting the distances for all abstract states as described in the code comments.
You can use the built-in implementation of Fast Downward to debug your code as explained
in exercise (c).
(c) Use the heuristic pdb(pattern=greedy(1000)) to find a good pattern with at most 1000
abstract states for each instance in the directory castle. Then run your implementation
from exercise (b) using the heuristic planopt pdb(pattern=P). For each instance use the
same pattern P used by the built-in implementation.
Compare the two implementations and discuss the preprocessing time, the search time, and
the number of expanded states excluding the last f-layer (printed as “Expanded until last
jump”). Repeat the experiment for 100000 abstract states and compare the results.
(d) In the files fast-downward/src/search/planopt heuristics/canonical pdbs.* you can
find an incomplete implementation of the canonical pattern database heuristic. Complete
the implementation in the methods build compatibility graph and compute heuristic
to create the compatibility graph for a given pattern collection and for computing the
heuristic value given the maximal cliques of that graph.
You can use the built-in implementation of Fast Downward to debug your code as explained
in exercise (e).
(e) Use the pattern collections provided with the script with at most 1000 abstract states to
solve each instance in the directory nomystery-opt11-strips. Run your implementation
from exercise (d) using the heuristic planopt cpdbs(patterns=C). For each instance use
the same pattern collection C used by the built-in implementation.
Compare the two implementations and discuss the total time, and the number of expanded
states excluding the last f-layer (printed as “Expanded until last jump”). Also compare
your results to using a single pattern database heuristic with up to 1000 abstract states as
in exercise (c).
The bash scripts can be used to run your experiments.