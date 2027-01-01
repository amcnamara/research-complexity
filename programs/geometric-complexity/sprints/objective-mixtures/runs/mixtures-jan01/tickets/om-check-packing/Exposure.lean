import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module

/-! A direct exposure of the allowed physical triples, then the costs
of normalizing a projection and extracting opposite readings. -/
namespace PackingReview
open Finset
section Score
variable {A B : Type*} [DecidableEq A] [DecidableEq B] (bank : A → B)

/-- A signed bit, with the chosen orientation already folded into the sign.
Different physical labels may be represented by the same signed bit. -/
abbrev Lit (A : Type*) := A × Bool

def flip (x : Lit A) : Lit A := (x.1, !x.2)

def weight (x y : Lit A) : ℤ :=
  if x.1 = y.1 then (if x.2 = y.2 then 4 else -2)
  else if bank x.1 = bank y.1 then 1
  else if x.2 = y.2 then 0 else 2

theorem symmetric (x y : Lit A) : weight bank x y = weight bank y x := by
  unfold weight
  simp only [eq_comm (a := y.1), eq_comm (a := y.2), eq_comm (a := bank y.1)]

theorem opposite (x z : Lit A) : weight bank x z + weight bank (flip x) z = 2 := by
  rcases x with ⟨a,i⟩
  rcases z with ⟨b,j⟩
  cases i <;> cases j <;> simp [weight,flip] <;> split_ifs <;> norm_num

theorem regular (x y : Lit A) (h : y ≠ flip x) :
    0 ≤ weight bank x y ∧ (weight bank x y = 0 ↔
        bank x.1 ≠ bank y.1 ∧ x.2 = y.2) := by
  rcases x with ⟨a,i⟩
  rcases y with ⟨b,j⟩
  by_cases e : a = b
  · subst b
    cases i <;> cases j <;> simp_all [weight, flip]
  · simp [weight,e]
    split_ifs <;> simp_all

/-- Every price is a nonnegative combination of triple indicators.
The edge weights expose precisely tight or aligned tripartite triples. -/
theorem expose (x y z : Lit A) :
    let v := weight bank x y + weight bank x z + weight bank y z
    0 ≤ v ∧ (v = 0 ↔ y = flip x ∨ z = flip x ∨ z = flip y ∨
        (bank x.1 ≠ bank y.1 ∧ bank x.1 ≠ bank z.1 ∧ bank y.1 ≠ bank z.1 ∧
         x.2 = y.2 ∧ x.2 = z.2)) := by
  have neg (a : Lit A) : weight bank a (flip a) = -2 := by
    rcases a with ⟨a,i⟩
    cases i <;> simp [weight, flip]
  dsimp only
  by_cases a : y = flip x
  · subst y
    rw [neg, add_assoc, opposite]
    simp
  by_cases b : z = flip x
  · subst z
    rw [neg,symmetric bank y (flip x)]
    have h := opposite bank x y
    constructor
    · omega
    · exact iff_of_true (by omega) (Or.inr (Or.inl rfl))
  by_cases c : z = flip y
  · subst z
    rw [neg,symmetric bank x y,symmetric bank x (flip y),opposite]
    simp
  obtain ⟨h₁,e₁⟩ := regular bank x y a
  obtain ⟨h₂,e₂⟩ := regular bank x z b
  obtain ⟨h₃,e₃⟩ := regular bank y z c
  refine ⟨by omega,?_⟩
  rw [show weight bank x y + weight bank x z + weight bank y z = 0 ↔
       weight bank x y = 0 ∧ weight bank x z = 0 ∧ weight bank y z = 0 by omega,
       e₁,e₂,e₃]
  simp only [a,b,c,false_or]
  exact ⟨fun h => ⟨h.1.1,h.2.1.1,h.2.2.1,h.1.2,h.2.1.2⟩,
    fun h => ⟨⟨h.1,h.2.2.2.1⟩,⟨h.2.1,h.2.2.2.2⟩,
      ⟨h.2.2.1,h.2.2.2.1.symm.trans h.2.2.2.2⟩⟩⟩
end Score

/-- After normalizing, weight each projected vertex by its bank mass
times its coefficient. Zero-mass vertices can have arbitrary placeholders. -/
theorem projected_vertex {I V : Type*} [AddCommGroup V] [Module ℝ V]
    (s : Finset I) (c m : I → ℝ) (image : I → V) (b : V) (f : V →ₗ[ℝ] ℝ)
    (hc : ∀ i ∈ s, 0 ≤ c i) (hm : ∀ i ∈ s, 0 ≤ m i)
    (total : 0 < ∑ i ∈ s, c i * m i)
    (eq : ∑ i ∈ s, (c i * m i) • image i = (∑ i ∈ s, c i * m i) • b)
    (top : ∀ i ∈ s, 0 < m i → f (image i) ≤ f b)
    (unique : ∀ i ∈ s, 0 < m i → f (image i) = f b → image i = b) :
    ∃ i ∈ s, 0 < c i ∧ 0 < m i ∧ image i = b := by
  obtain ⟨i,hi,h⟩ := exists_ne_zero_of_sum_ne_zero total.ne'
  have pos := lt_of_le_of_ne (mul_nonneg (hc i hi) (hm i hi)) h.symm
  have hci := pos_of_mul_pos_left pos (hm i hi)
  have hmi := pos_of_mul_pos_right pos (hc i hi)
  have nn (j : I) (hj : j ∈ s) :
      0 ≤ c j * m j * (f b - f (image j)) := by
    rcases (hm j hj).eq_or_lt with h₀ | h₀
    · simp [← h₀]
    · exact mul_nonneg (mul_nonneg (hc j hj) h₀.le) (sub_nonneg.mpr (top j hj h₀))
  have e := congrArg f eq
  simp only [map_sum,map_smul,smul_eq_mul] at e
  have hz : ∑ j ∈ s, c j * m j * (f b - f (image j)) = 0 := by
    simp_rw [mul_sub]
    rw [sum_sub_distrib, ← sum_mul, e, sub_self]
  have v := (sum_eq_zero_iff_of_nonneg nn).mp hz i hi
  exact ⟨i,hi,hci,hmi,unique i hi hmi
    (sub_eq_zero.mp ((mul_eq_zero.mp v).resolve_left h)).symm⟩

/-- Work with actual atoms, including any number of zero readings.
The conclusion gives two different projected types if readings
depend only on type. -/
theorem two_atoms {I A : Type*} (s : Finset I) (w r : I → ℝ) (kind : I → A)
    (hw : ∀ i ∈ s, 0 < w i) (zero : ∑ i ∈ s, w i*r i = 0)
    (change : ∃ i ∈ s, r i ≠ 0)
    (same : ∀ i ∈ s, ∀ j ∈ s, kind i = kind j → r i = r j) :
    ∃ i ∈ s, ∃ j ∈ s, r i < 0 ∧ 0 < r j ∧ kind i ≠ kind j := by
  obtain ⟨a,ha,ne⟩ := change
  have h : ∃ i ∈ s, r i < 0 := by
    by_contra! no
    have nn (i : I) (hi : i ∈ s) := mul_nonneg (hw i hi).le (no i hi)
    have e := (sum_eq_zero_iff_of_nonneg nn).mp zero a ha
    exact ne ((mul_eq_zero.mp e).resolve_left (hw a ha).ne')
  have g : ∃ j ∈ s, 0 < r j := by
    by_contra! no
    have nn (j : I) (hj : j ∈ s) := neg_nonneg.mpr
      (mul_nonpos_of_nonneg_of_nonpos (hw j hj).le (no j hj))
    have e := (sum_eq_zero_iff_of_nonneg nn).mp
      (by rw [sum_neg_distrib,zero,neg_zero]) a ha
    exact ne ((mul_eq_zero.mp (neg_eq_zero.mp e)).resolve_left (hw a ha).ne')
  obtain ⟨i,hi,neg⟩ := h
  obtain ⟨j,hj,pos⟩ := g
  exact ⟨i,hi,j,hj,neg,pos,fun e => (neg.trans pos).ne (same i hi j hj e)⟩

#print axioms symmetric
#print axioms opposite
#print axioms regular
#print axioms expose
#print axioms projected_vertex
#print axioms two_atoms

end PackingReview
