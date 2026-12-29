import Mathlib.Tactic

/-! Algebra and counting for suffix-dependent choices. The domain supplied to
the first lemma has fixed restrictions on the kernel and fixed label locations. -/
namespace LiftThree.Selective

section Kernel
variable {X F I : Type*} [AddCommGroup X] [AddCommGroup F]

/-- Holding the restriction on A fixed, a common true lift forces equal
measured values at every request, even for two different projection rows. -/
theorem recover (A : Set X) (π σ : X →+ F) (same : Set.EqOn π σ A)
    (v y : I → X) (diff : ∀ i, v i - y i ∈ A)
    (left : ∀ i, π (y i) = 0) (right : ∀ i, σ (y i) = 0) :
    (fun i => π (v i)) = (fun i => σ (v i)) := by
  funext i
  have e := same (diff i)
  rwa [map_sub, left, sub_zero, map_sub, right, sub_zero] at e

/-- The projection that a previous group needed has now lost an operand. -/
theorem silence (Q : X →+ F) (x : X →+ F) (V : AddSubgroup X)
    (kill : ∀ u ∈ V, Q u = 0 → x u = 0)
    {v : X} (hv : v ∈ V) (seen : x v ≠ 0) :
    ¬∃ u ∈ V, x u = 0 ∧ Q u = Q v := by
  rintro ⟨u, hu, zero, e⟩
  have h := kill (v - u) (V.sub_mem hv hu) (by rw [map_sub, e, sub_self])
  rw [map_sub, zero, sub_zero] at h
  exact seen h

end Kernel

/-- A uniform bound on the children per fixed preceding tuple. -/
theorem branches {X Y : Type*} [DecidableEq Y] (f : X → Y) (s : Finset X)
    (b : ℕ) (small : ∀ y ∈ s.image f, (s.filter fun x => f x = y).card ≤ b) :
    s.card ≤ (s.image f).card * b := by
  classical
  calc
    _ = ∑ y ∈ s.image f, (s.filter fun x => f x = y).card :=
      Finset.card_eq_sum_card_fiberwise (by intro x hx; exact Finset.mem_image_of_mem f hx)
    _ ≤ ∑ _y ∈ s.image f, b := Finset.sum_le_sum small
    _ = _ := by simp

/-- A convenient exact constant after the logarithmic tuple comparison. -/
theorem manyNames (r a p s : ℕ) (hr : 0 < r) (hs : 32 * s ≤ r)
    (mass : r*a ≤ 16 * (2*r*p+s*(a-p))) : a ≤ 64*p := by
  have h : 32 * s * (a - p) ≤ r*a :=
    Nat.mul_le_mul hs (Nat.sub_le a p)
  apply Nat.le_of_mul_le_mul_left _ hr
  nlinarith

/-- Within a cut and reader, compare a variable coordinate at a later name
to any wire fixed on that comparison domain. -/
theorem different {X I : Type*} (signal : I → X → Bool) (i j : I)
    (x y : X) (change : signal i x ≠ signal i y) (fixed : signal j x = signal j y) :
    i ≠ j := by
  rintro rfl
  exact change fixed

#print axioms recover
#print axioms silence
#print axioms branches
#print axioms manyNames
#print axioms different

end LiftThree.Selective
