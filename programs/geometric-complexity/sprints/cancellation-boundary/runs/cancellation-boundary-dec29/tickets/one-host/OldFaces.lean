import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! A face of a cube meeting a set of diagonal vertices must expose a
corner crossing all their varying coordinates. The application to the
old scores and to Minkowski sums is outside this file. -/

namespace OldFaces
open Finset
noncomputable section

variable {I : Type*} [Fintype I] [DecidableEq I]
def bit (x : Bool) : ℝ := if x then 1 else 0
def price (a : I → ℝ) (x : I → Bool) := ∑ i, a i * bit (x i)

private theorem single (a : I → ℝ) (w : I → Bool)
    (win : ∀ x, price a x ≤ price a w) (i : I) (q : Bool) :
    a i * bit q ≤ a i * bit (w i) := by
  have h := win (Function.update w i q)
  unfold price at h
  rw [← add_sum_erase _ _ (mem_univ i), ← add_sum_erase _ (fun j => a j * bit (w j))
    (mem_univ i)] at h
  have eq : (∑ j ∈ univ.erase i, a j * bit (Function.update w i q j)) =
      ∑ j ∈ univ.erase i, a j * bit (w j) := by
    exact sum_congr rfl fun j hj => by rw [Function.update_of_ne (mem_erase.mp hj).1]
  rw [eq, Function.update_self] at h
  exact le_of_add_le_add_right h

private theorem vanishes (a : I → ℝ) (x y : I → Bool)
    (hx : ∀ z, price a z ≤ price a x) (hy : ∀ z, price a z ≤ price a y)
    (i : I) (diff : x i ≠ y i) : a i = 0 := by
  have h := le_antisymm (single a y hy i (x i)) (single a x hx i (y i))
  cases ex : x i <;> cases ey : y i <;> simp [ex, ey, bit] at diff h
  all_goals linarith

theorem hits (a b : I → ℝ) (W : Finset (I → Bool)) (w : I → Bool) (hw : w ∈ W)
    (win : ∀ z ∈ W, ∀ x y, price a x + price b y ≤ price a z + price b z) :
    ∃ (k : ℕ) (x y : I → Bool), W.card ≤ 2^k ∧
      (∀ u v, price a u + price b v ≤ price a x + price b y) ∧
      (∑ i, (bit (x i) - bit (y i))) = (k : ℝ) := by
  classical
  let S := univ.filter fun i => a i = 0 ∧ b i = 0
  have ha (z) (hz : z ∈ W) (x) : price a x ≤ price a z :=
    le_of_add_le_add_right (win z hz x z)
  have hb (z) (hz : z ∈ W) (y) : price b y ≤ price b z :=
    le_of_add_le_add_left (win z hz z y)
  let code : W → (S → Bool) := fun z i => z.val i.val
  have inj : Function.Injective code := by
    intro u v h
    apply Subtype.ext
    funext i
    by_contra ne
    have hi : i ∈ S := mem_filter.mpr ⟨mem_univ i,
      vanishes a u.val v.val (ha _ u.property) (ha _ v.property) i ne,
      vanishes b u.val v.val (hb _ u.property) (hb _ v.property) i ne⟩
    exact ne (congrFun h ⟨i, hi⟩)
  let x := fun i => if i ∈ S then true else w i
  let y := fun i => if i ∈ S then false else w i
  refine ⟨S.card, x, y, ?_, ?_, ?_⟩
  · simpa using (Fintype.card_le_of_injective code inj)
  · intro u v
    refine (win w hw u v).trans_eq ?_
    unfold price
    rw [← sum_add_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    by_cases hi : i ∈ S
    · obtain ⟨h, h'⟩ := (mem_filter.mp hi).2
      simp [h, h']
    · simp [x, y, hi]
  · have e (i : I) : bit (x i) - bit (y i) = if i ∈ S then 1 else 0 := by
      by_cases hi : i ∈ S <;> simp [bit, x, y, hi]
    simp_rw [e]
    simp

#print axioms hits
end
end OldFaces
