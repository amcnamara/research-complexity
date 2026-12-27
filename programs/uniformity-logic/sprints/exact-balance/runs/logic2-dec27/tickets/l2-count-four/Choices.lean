import Std

/- Exactly one mark in each cluster, then multiplicative normalization.
The input to 'separate' is the list of mark counts, not a list of graph vertices. -/
namespace Clusters

theorem lower (c : List Nat) (pos : ∀ i ∈ c, 1 ≤ i) : c.length ≤ c.sum := by
  induction c with
  | nil => simp
  | cons i t ih =>
    have hi := pos i (by simp)
    have ht := ih (fun j hj => pos j (List.mem_cons_of_mem _ hj))
    simp only [List.length_cons, List.sum_cons]
    omega

theorem separate (c : List Nat) (pos : ∀ i ∈ c, 1 ≤ i) :
    c.sum = c.length ↔ ∀ i ∈ c, i = 1 := by
  induction c with
  | nil => simp
  | cons i t ih =>
    have hi := pos i (by simp)
    have good : ∀ j ∈ t, 1 ≤ j := fun j hj => pos j (List.mem_cons_of_mem _ hj)
    have ht := lower t good
    have equiv := ih good
    simp only [List.length_cons, List.sum_cons, List.forall_mem_cons]
    rw [← equiv]
    omega

/-- Keep independent palette labels along each of the specified clusters.
A size i with a palette of a colours has sum of weights p(i). -/
def paint (w : Nat → Nat) (a : Nat) (s : List Nat) : Nat :=
  match s with
  | [] => 1
  | i :: t => ((List.range a).map (fun j => w j ^ i * paint w a t)).sum

theorem factor (xs : List Nat) (c : Nat) :
    (xs.map (fun u => u*c)).sum = xs.sum * c := by
  induction xs with
  | nil => simp
  | cons i t ih => simp [ih, Nat.add_mul]

def multiply : List Nat → Nat
  | [] => 1
  | i :: t => i * multiply t

theorem powers (w : Nat → Nat) (a : Nat) (s : List Nat) :
    paint w a s =
      multiply (s.map (fun i => ((List.range a).map (fun j => w j ^ i)).sum)) := by
  induction s with
  | nil => simp [paint, multiply]
  | cons i t ih =>
    have h := factor ((List.range a).map (fun j => w j ^ i)) (paint w a t)
    simp only [List.map_map, Function.comp_def] at h
    simp only [paint, List.map_cons, multiply]
    rw [h, ih]

def chooseOne (s : List Nat) : Nat :=
  match s with
  | [] => 1
  | i :: t => ((List.range i).map (fun _ => chooseOne t)).sum

theorem normalize (s : List Nat) : chooseOne s = multiply s := by
  induction s with
  | nil => simp [chooseOne, multiply]
  | cons i t ih =>
    simp [chooseOne, ih, List.map_const', multiply]

#print axioms separate
#print axioms powers
#print axioms normalize
end Clusters
