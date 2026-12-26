import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Algebraic part of the surplus argument. The hypothesis on each centered
moment comes from the injection rule or a permanent bound in proof.md.
The two fixed-row tests u,v are scaled by the number of holes.
-/
namespace Surplus
open Finset
noncomputable section

variable {Ω I : Type} [Fintype Ω] [Fintype I] [DecidableEq I]

def ev (w f : Ω → ℝ) : ℝ := ∑ x, w x * f x

def residual (g : I → Ω → ℝ) (J : Finset I) (x : Ω) : ℝ :=
  ∏ i ∈ Jᶜ, g i x

/-- Expand once in the number of omitted rows. -/
theorem expand (w h : Ω → ℝ) (a : I → ℝ) (g : I → Ω → ℝ) :
    ev w (fun x => h x * ∏ i, (a i + g i x)) =
      ∑ J : Finset I, (∏ i ∈ J, a i) * ev w (fun x => h x * residual g J x) := by
  unfold ev residual
  simp_rw [Fintype.prod_add, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => ?_
  ring

/-- All omitted sets of size at least two give zero. -/
theorem twoLevels (f : Finset I → ℝ) (h : ∀ J, 2 ≤ J.card → f J = 0) :
    ∑ J, f J = f ∅ + ∑ i, f {i} := by
  have hf (J : Finset I) :
      f J = (if J = ∅ then f ∅ else 0) +
        ∑ i : I, if J = {i} then f {i} else 0 := by
    by_cases he : J = ∅
    · simp [he, Ne.symm (singleton_ne_empty _)]
    by_cases hs : J.card = 1
    · obtain ⟨j, rfl⟩ := card_eq_one.mp hs
      simp
    have hn (i : I) : J ≠ {i} := fun eq => hs (eq ▸ card_singleton i)
    have hp := card_pos.mpr (nonempty_iff_ne_empty.mpr he)
    simp [h J (by omega), he, hn]
  calc
    _ = ∑ J : Finset I, ((if J = ∅ then f ∅ else 0) +
          ∑ i : I, if J = {i} then f {i} else 0) := sum_congr rfl fun J _ => hf J
    _ = _ := by rw [sum_add_distrib, sum_comm (s := univ) (t := univ) (f :=
        fun (J : Finset I) (i : I) => if J = {i} then f {i} else 0)]; simp

/-- Above the truncation order, selecting both collision rows contributes zero.
With no omission, selecting even one of them contributes zero. -/
structure Cutoff (w u v : Ω → ℝ) (g : I → Ω → ℝ) : Prop where
  injective : ∀ J : Finset I, 2 ≤ J.card →
    ev w (fun x => u x * v x * residual g J x) = 0
  both : ∀ i : I, ev w (fun x =>
    (u x - 1) * (v x - 1) * residual g {i} x) = 0
  left : ev w (fun x => (u x - 1) * residual g ∅ x) = 0
  right : ev w (fun x => (v x - 1) * residual g ∅ x) = 0
  pair : ev w (fun x => (u x - 1) * (v x - 1) * residual g ∅ x) = 0

lemma removePair (w u v r : Ω → ℝ)
    (hc : ev w (fun x => (u x - 1) * (v x - 1) * r x) = 0) :
    ev w (fun x => u x * v x * r x) =
      ev w (fun x => u x * r x) + ev w (fun x => v x * r x) - ev w r := by
  have eq : ev w (fun x => (u x - 1) * (v x - 1) * r x) =
      ev w (fun x => u x * v x * r x) -
        (ev w (fun x => u x * r x) + ev w (fun x => v x * r x) - ev w r) := by
    unfold ev
    rw [← sum_add_distrib, ← sum_sub_distrib, ← sum_sub_distrib]
    refine sum_congr rfl fun _ _ => ?_
    ring
  exact sub_eq_zero.mp (eq.symm.trans hc)

theorem collision (w u v : Ω → ℝ) (a : I → ℝ) (g : I → Ω → ℝ)
    (h : Cutoff w u v g) :
    ev w (fun x => u x * v x * ∏ i, (a i + g i x)) =
      ev w (residual g ∅) +
      ∑ i, a i * (ev w (fun x => u x * residual g {i} x) +
        ev w (fun x => v x * residual g {i} x) - ev w (residual g {i})) := by
  rw [expand w (fun x => u x * v x) a g, twoLevels]
  · have hu := h.left
    have hv := h.right
    simp only [ev, sub_mul, one_mul, mul_sub, sum_sub_distrib, sub_eq_zero] at hu hv
    congr 1
    · rw [prod_empty, one_mul, removePair w u v (residual g ∅) h.pair]
      unfold ev
      rw [hu, hv, add_sub_cancel_right]
    · refine sum_congr rfl fun i _ => ?_
      rw [prod_singleton, removePair w u v (residual g {i}) (h.both i)]
  · intro J hJ
    rw [h.injective J hJ, mul_zero]

/-- Plug in the unpinned and pinned estimates. In the application b = 2^(-n). -/
theorem collisionBound (w u v : Ω → ℝ) (a : I → ℝ) (g : I → Ω → ℝ)
    (h : Cutoff w u v g) (ha : ∀ i, |a i| ≤ 1) (b : ℝ)
    (full : |ev w (residual g ∅)| ≤ b)
    (free : ∀ i, |ev w (residual g {i})| ≤ 2 * b)
    (pinU : ∀ i, |ev w (fun x => u x * residual g {i} x)| ≤ 4 * b)
    (pinV : ∀ i, |ev w (fun x => v x * residual g {i} x)| ≤ 4 * b) :
    |ev w (fun x => u x * v x * ∏ i, (a i + g i x))| ≤
      (1 + 10 * (Fintype.card I : ℝ)) * b := by
  rw [collision w u v a g h]
  refine (abs_add_le _ _).trans ?_
  calc
    _ ≤ b + ∑ _i : I, 10 * b := by
      refine add_le_add full ((abs_sum_le_sum_abs _ _).trans ?_)
      refine sum_le_sum fun i _ => ?_
      rw [abs_mul]
      refine (mul_le_mul_of_nonneg_right (ha i) (abs_nonneg _)).trans ?_
      rw [one_mul]
      refine (abs_sub _ _).trans ?_
      refine (add_le_add ((abs_add_le _ _).trans (add_le_add (pinU i) (pinV i)))
        (free i)).trans ?_
      linarith
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]; ring

/-- Weak duality with the column bound written without denominators. -/
theorem cost {K : Type} [Fintype K] (w : Ω → ℝ) (c : K → ℝ)
    (W : K → Ω → ℝ) (s B : ℝ) (mass : ∑ x, w x = 1)
    (identity : ∀ x, ∑ k, c k * W k x = 1)
    (cols : ∀ k, |s * ev w (W k)| ≤ B) :
    s ≤ (∑ k, |c k|) * B := by
  have e : ∑ k, c k * (s * ev w (W k)) = s := by
    unfold ev
    simp_rw [mul_sum]
    rw [sum_comm]
    calc
      _ = ∑ x, s * w x * ∑ k, c k * W k x := by
        refine sum_congr rfl fun x _ => ?_
        rw [mul_sum]
        refine sum_congr rfl fun k _ => ?_
        ring
      _ = _ := by simp_rw [identity, mul_one]; rw [← mul_sum, mass, mul_one]
  calc
    s ≤ |s| := le_abs_self _
    _ = |∑ k, c k * (s * ev w (W k))| := by rw [e]
    _ ≤ _ := by
      rw [sum_mul]
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun k _ => ?_)
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (cols k) (abs_nonneg _)

/-- In the complementary-box obstruction, H denotes the bare collision.
No assumption on the top moment or symmetry is needed. -/
theorem complement (w H : Ω → ℝ) (f : I → Ω → ℝ)
    (vanish : ∀ J : Finset I, 2 ≤ J.card →
      ev w (fun x => H x * residual f J x) = 0) :
    ev w (fun x => H x * ∏ i, f i x) -
    (-1 : ℝ) ^ Fintype.card I * ev w (fun x => H x * ∏ i, (1 - f i x)) =
      ∑ i, ev w (fun x => H x * residual f {i} x) := by
  have e := expand w H (fun _ : I => -1) f
  rw [twoLevels] at e
  · have flip (x : Ω) : ∏ i, (-1 + f i x) =
        (-1 : ℝ) ^ Fintype.card I * ∏ i, (1 - f i x) := by
      rw [← card_univ, ← prod_const, ← prod_mul_distrib]
      exact prod_congr rfl fun _ _ => by ring
    have expandFlip :
        ev w (fun x => H x * ∏ i, (-1 + f i x)) =
        (-1 : ℝ) ^ Fintype.card I * ev w (fun x => H x * ∏ i, (1 - f i x)) := by
      unfold ev
      rw [mul_sum]
      refine sum_congr rfl fun x _ => ?_
      simp only [flip]
      ring
    rw [← expandFlip, e]
    simp only [prod_empty, one_mul, prod_singleton, neg_mul, sum_neg_distrib]
    have top : residual f ∅ = fun x => ∏ i, f i x := by
      funext x
      simp [residual]
    rw [top]
    ring
  · intro J hJ
    rw [vanish J hJ, mul_zero]

#print axioms collision
#print axioms collisionBound
#print axioms cost
#print axioms complement

end
end Surplus
