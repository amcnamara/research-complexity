import Mathlib.Data.List.Sort

namespace OrderingTable

/-- Bit of the lexicographically indexed (u,v), u < v < 5. -/
def bit (q u v : Nat) : Bool :=
  q.testBit (([0,4,7,9,10].getD u 10) + v - u - 1)

def beats (q i j : Nat) : Bool :=
  if i < j then bit q i j else if j < i then !(bit q j i) else false

def mask (q i j k x : Nat) : Nat :=
  (if beats q x i then 1 else 0) +
  (if beats q x j then 2 else 0) +
  (if beats q x k then 4 else 0)

/-- Encode both outsider masks as two decimal digits, smaller first. -/
def entry (q i j k : Nat) : List Nat :=
  if beats q i j && beats q j k && beats q k i then
    match ((List.range 5).filter fun x => x != i && x != j && x != k).map
        (mask q i j k) with
    | [u,v] => [10 * min u v + max u v]
    | _ => [99]
  else []

def counts (q : Nat) : List Nat :=
  (List.range 5).flatMap fun i => (List.range 5).flatMap fun j =>
    (List.range 5).flatMap fun k => entry q i j k

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

theorem tables :
    (counts 844).insertionSort (· ≤ ·) = [1,2,3,4,5,6] ∧
    (counts 10).insertionSort (· ≤ ·) = [1,2,4,13,26,37,45,57,67] ∧
    (counts 12).insertionSort (· ≤ ·) = [12,13,14,16,24,25,26,34,35,36,45,56] ∧
    (counts 41).insertionSort (· ≤ ·) = [3,5,6,12,14,17,24,27,35,36,47,56] ∧
    (counts 76).insertionSort (· ≤ ·) = [16,16,16,16,16,25,25,25,25,25,34,34,34,34,34] := by
  decide +kernel

def five (l : List Nat) := l ++ l ++ l ++ l ++ l

/-- Ordered alignments of all three positions, not just one per cycle. -/
theorem cancellation :
    (five (counts 10 ++ counts 41) ++ counts 76).insertionSort (· ≤ ·) =
    (five (counts 844 ++ counts 12 ++ [17,27,37,47,57,67])).insertionSort (· ≤ ·) := by
  decide +kernel

theorem noMinima :
    [844,10,12,41,76].all (fun q => (List.range 5).all
      (fun i => (List.range 5).any (fun j => beats q j i))) = true := by
  decide +kernel

#print axioms tables
#print axioms cancellation
#print axioms noMinima
end OrderingTable
