import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LinkWeights
open Finset
variable {I J : Type*} [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J]

omit [DecidableEq J] in
theorem residualBounds (u : ℝ) (hu : 0 ≤ u) (c : J → ℝ)
    (h : ∀ j, 0 ≤ c j ∧ c j ≤ u) :
    (Fintype.card J : ℝ)*u ≤ 2 * Fintype.card J * u - ∑ j, c j ∧
    2 * (Fintype.card J : ℝ) * u - ∑ j, c j ≤ 2 * Fintype.card J * u := by
  have hn := sum_nonneg (s := univ) fun j _ => (h j).1
  have ht : (∑ j, c j) ≤ (Fintype.card J : ℝ)*u := by
    calc
      _ ≤ ∑ _j : J, u := sum_le_sum fun j _ => (h j).2
      _ = _ := by simp
  have := mul_nonneg (Nat.cast_nonneg (Fintype.card J) : (0:ℝ) ≤ _) hu
  constructor <;> linarith

theorem splitBound {p b M : ℝ} (hp : 0 ≤ p) (hb : 0 ≤ b) (hM : 0 < M) :
    let F := min p (M*b)
    let G := M*b - F
    0 ≤ F ∧ 0 ≤ G ∧ F + G = M*b ∧
    (0 < F ∨ 0 < G → 0 < b) ∧ (p ≤ M*b → F = p) := by
  dsimp
  have hmin : 0 ≤ min p (M*b) := le_min hp (mul_nonneg hM.le hb)
  have hsub := sub_nonneg.mpr (min_le_right p (M*b))
  refine ⟨hmin,hsub,by ring,?_,fun h => min_eq_left h⟩
  intro h
  apply pos_of_mul_pos_right (a := M) _ hM.le
  rcases h with h|h <;> linarith

omit [Fintype I] [Fintype J] [DecidableEq I] in
/-- Every left coefficient has exactly the same support as the common
    right coefficient. The membership condition only applies to nonzero loads. -/
theorem leftSupport (S : J → Finset I) (l : I → ℝ) (a : I → J) (d : ℝ)
    (hd : 0 < d) (hl : ∀ i, 0 ≤ l i) (ha : ∀ i, 0 < l i → i ∈ S (a i))
    (j : J) (i : I) :
    let g := (∑ h ∈ S j, l h) / d
    let f := g + if j = a i then l i else 0
    0 ≤ g ∧ 0 ≤ f ∧ (0 < f ↔ 0 < g) ∧ (0 < g ↔ 0 < ∑ h ∈ S j, l h) := by
  have hn : 0 ≤ ∑ h ∈ S j, l h := sum_nonneg fun h _ => hl h
  have hg := div_nonneg hn hd.le
  have e : 0 < (∑ h ∈ S j, l h) / d ↔ 0 < ∑ h ∈ S j, l h :=
    ⟨fun h => by simpa only [zero_mul] using (lt_div_iff₀ hd).mp h,
     fun h => div_pos h hd⟩
  dsimp
  by_cases hij : j = a i
  · rw [if_pos hij]
    refine ⟨hg,add_nonneg hg (hl i),⟨fun h => ?_, fun h => by linarith [hl i]⟩,e⟩
    rcases (hl i).eq_or_lt with hi|hi
    · linarith
    · exact e.mpr (sum_pos' (fun h _ => hl h) ⟨i, hij.symm ▸ ha i hi, hi⟩)
  · rw [if_neg hij, add_zero]
    exact ⟨hg,hg,Iff.rfl,e⟩

omit [DecidableEq I] in
theorem pairCost (S : J → Finset I) (l : I → ℝ) (a : I → J) (b g : J → ℝ)
    (M : ℝ) (F G : J → I → ℝ) (p : I → ℝ)
    (hsplit : ∀ j i, F j i + G j i = M * b j)
    (hcost : ∀ j, (Fintype.card I : ℝ) * g j * M = ∑ i ∈ S j, l i)
    (hroute : ∀ i, l i * F (a i) i = l i * p i) :
    (∑ j, ∑ i, ((g j + if j = a i then l i else 0) * F j i + g j * G j i)) =
    (∑ j, (∑ i ∈ S j, l i) * b j) + ∑ i, l i * p i := by
  have step (j : J) (i : I) :
      (g j + if j = a i then l i else 0) * F j i + g j * G j i =
      g j * (M * b j) + if j = a i then l i * F j i else 0 := by
    rw [← hsplit j i]
    split <;> ring
  simp only [step, sum_add_distrib]
  congr 1
  · apply sum_congr rfl
    intro j _
    rw [← hcost, sum_const, card_univ, nsmul_eq_mul]
    ring
  · rw [sum_comm]
    simpa using sum_congr (s₁ := univ) rfl (fun i _ => hroute i)

omit [DecidableEq J] in
theorem rebuild (S : J → Finset I) (l r p : I → ℝ) (b : J → ℝ) (d : ℝ)
    (he : ∀ i, p i = d * r i - ∑ j, if i ∈ S j then b j else 0) :
    (∑ j, (∑ i ∈ S j, l i) * b j) + ∑ i, l i * p i = d * (∑ i, l i * r i) := by
  have aux (j : J) : (∑ i ∈ S j, l i) * b j =
      ∑ i, l i * (if i ∈ S j then b j else 0) := by
    simp only [sum_mul, mul_ite, mul_zero, ← sum_filter]
    simp
  simp only [aux, he, mul_sub, sum_sub_distrib, mul_sum]
  rw [sum_comm, add_sub_cancel]
  exact sum_congr rfl fun _ _ => mul_left_comm _ _ _

#print axioms residualBounds
#print axioms splitBound
#print axioms leftSupport
#print axioms pairCost
#print axioms rebuild
end LinkWeights
