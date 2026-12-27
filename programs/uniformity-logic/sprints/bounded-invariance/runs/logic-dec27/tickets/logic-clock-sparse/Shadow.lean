import Std

namespace Shadow

variable {S : Type}

def itr (f : S → S) (x : S) : Nat → S
  | 0 => x
  | n+1 => f (itr f x n)

theorem add (f : S → S) (x : S) (p q : Nat) :
    itr f x (p+q) = itr f (itr f x p) q := by
  induction q with
  | zero => rfl
  | succ q ih =>
    exact congrArg f ih

/-- The effect of the last part of a closed path contains the actual
    state s. Minimal image size along the last part implies the
    equality of images below, by containment and finite cardinality. -/
theorem close (f last : S → S) (s : S) (i p : Nat)
    (actual : ∃ t, last t = s)
    (same : ∀ x, (∃ t, itr f t i = x) ↔ ∃ t, last t = x)
    (periodic : ∀ t, itr f t i = itr f t (i+p)) :
    itr f s p = s := by
  obtain ⟨t, rfl⟩ := (same s).mpr actual
  exact (add f t i p).symm.trans (periodic t).symm

theorem no_sink (f : S → S) (sink s : S) (absorbs : f sink = sink)
    (alive : s ≠ sink) (p : Nat) (loop : itr f s p = s)
    (j : Nat) (le : j ≤ p) : itr f s j ≠ sink := by
  have fixed : ∀ k, itr f sink k = sink := by
    intro k
    induction k with
    | zero => rfl
    | succ k ih => exact (congrArg f ih).trans absorbs
  intro hit
  have h := add f s j (p-j)
  rw [Nat.add_sub_of_le le, loop, hit, fixed] at h
  exact alive h

/-- A fixed choice of H identifies stretches ending after at least H
    matching steps. Disjoint stretches have only H short endpoints each. -/
def short (H : Nat) (ns : List Nat) := (ns.map (Nat.min H)).sum

theorem boundary (H : Nat) (ns : List Nat) : short H ns ≤ H*ns.length := by
  induction ns with
  | nil => simp [short]
  | cons n ns ih =>
    change Nat.min H n + short H ns ≤ H*(ns.length+1)
    rw [Nat.mul_add, Nat.mul_one]
    have t : Nat.min H n ≤ H := Nat.min_le_left H n
    omega

#print axioms close
#print axioms no_sink
#print axioms boundary
end Shadow
