import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Nat.Basic
import Mathlib.Order.Monotone.Basic

namespace OrderMixing

open Finset

/-- A monotone bit can register only one adjacent increase on a list. -/
theorem uniqueStep (f : ℕ → ℕ) (mono : Monotone f) {a b : ℕ}
    (a₀ : f a = 0) (a₁ : f (a + 1) = 1)
    (b₀ : f b = 0) (b₁ : f (b + 1) = 1) : a = b := by
  rcases lt_trichotomy a b with hab | eq | hba
  · have le := mono (show a + 1 ≤ b from hab)
    omega
  · exact eq
  · have le := mono (show b + 1 ≤ a from hba)
    omega

/-- The observation of each pure wire is local to one side of one pair.
For each pair delete on one unobserved side or leave it fixed. The lower
comparison factors through the observations of this clamp alone. -/
theorem simultaneous {X I S : Type} [Preorder X]
    (p : X → ℕ) (mono : Monotone p) (lo hi : ℕ)
    (base : X) (member : lo ≤ p base ∧ p base ≤ hi)
    (change : (I → Bool) → X) (down : ∀ u, change u ≤ base)
    (obs : X → S → Bool) (color : S → I × Bool)
    (locality : ∀ u v s, u (color s).1 = v (color s).1 →
      obs (change u) s = obs (change v) s)
    (keep : ∀ u s, u (color s).1 = false → obs (change u) s = obs base s)
    (side : I → Bool)
    (other : ∀ u s, (color s).2 ≠ side (color s).1 →
      obs (change u) s = obs base s)
    (miss : ∀ i s, color s = (i, side i) →
      ∀ u, u i ≠ false → (∀ j, j ≠ i → u j = false) → obs (change u) s = obs base s)
    (factor : ∀ x y, obs x = obs y → lo ≤ p x → lo ≤ p y)
    (u : I → Bool) : lo ≤ p (change u) ∧ p (change u) ≤ hi := by
  classical
  refine ⟨factor base _ ?_ member.1, (mono (down u)).trans member.2⟩
  symm
  funext s
  by_cases active : u (color s).1 = false
  · exact keep u s active
  by_cases eq : (color s).2 = side (color s).1
  · let i := (color s).1
    let v : I → Bool := fun j => if j = i then u j else false
    have h : color s = (i, side i) := Prod.ext rfl eq
    exact (locality u v s (by simp [v, i])).trans
      (miss i s h v (by simpa [v, i] using active) (by intro j ne; simp [v, ne]))
  exact other u s eq

variable {I J : Type} [Fintype I] [DecidableEq I] [Fintype J]
variable {A : I → Type} [∀ i, Fintype (A i)] [∀ i, DecidableEq (A i)]

/-- Integer moment bound for the meeting cover. Lists may have different
lengths. The covering bin may depend arbitrarily on the entire vector t. -/
theorem moment (T : J → (i : I) → Finset (A i)) (h r : ℕ)
    (cover : ∀ t : (i : I) → A i,
      ∃ j, h ≤ (univ.filter (fun i => t i ∈ T j i)).card) :
    Fintype.card ((i : I) → A i) * (1 + r) ^ h ≤
      ∑ j, ∏ i, (Fintype.card (A i) + (T j i).card * r) := by
  let w (j : J) (i : I) (a : A i) : ℕ := if a ∈ T j i then 1 + r else 1
  have col (j : J) (i : I) :
      ∑ a, w j i a = Fintype.card (A i) + (T j i).card * r := by
    calc
      ∑ a, w j i a = ∑ a : A i, (1 + if a ∈ T j i then r else 0) := by
        apply sum_congr rfl
        intro a _
        by_cases e : a ∈ T j i <;> simp [w, e]
      _ = _ := by
        rw [sum_add_distrib, ← sum_filter]
        simp
  have row (t : (i : I) → A i) : (1 + r) ^ h ≤ ∑ j, ∏ i, w j i (t i) := by
    obtain ⟨j, hits⟩ := cover t
    calc
      (1 + r) ^ h ≤ (1 + r) ^ (univ.filter (fun i => t i ∈ T j i)).card :=
        Nat.pow_le_pow_right (by omega) hits
      _ = ∏ i, w j i (t i) := by
        rw [← prod_const, prod_filter]
      _ ≤ ∑ j, ∏ i, w j i (t i) :=
        single_le_sum (f := fun j => ∏ i, w j i (t i))
          (fun _ _ => Nat.zero_le _) (mem_univ j)
  calc
    _ = ∑ _t : (i : I) → A i, (1 + r) ^ h := by simp
    _ ≤ ∑ t : (i : I) → A i, ∑ j, ∏ i, w j i (t i) := sum_le_sum fun t _ => row t
    _ = _ := by
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      rw [← Fintype.prod_sum (w j)]
      exact prod_congr rfl (fun i _ => col j i)

#print axioms uniqueStep
#print axioms simultaneous
#print axioms moment

end OrderMixing
