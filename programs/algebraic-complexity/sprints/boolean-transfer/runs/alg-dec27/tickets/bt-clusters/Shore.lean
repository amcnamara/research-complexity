import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
The cluster cancellation and shore comparison. Instead of dividing by the
number of edge assignments, take raw sums. The common test value or the
terminal imbalance is assumed. The assignments and signs are abstract.
-/

namespace ClusterShore

open Finset
noncomputable section

variable {V Ω J : Type} [Fintype V] [DecidableEq V] [Fintype Ω] [Fintype J]

def toggle (i : V) (a : V → Bool) (v : V) : Bool :=
  if v = i then !(a v) else a v

def character (y : V → ℝ) (a : V → Bool) : ℝ :=
  ∏ v, if a v then y v else 1

def coeff (y : Ω → V → ℝ) (f : Ω → ℝ) (a : V → Bool) : ℝ :=
  ∑ z, f z * character (y z) a

def supported (W : Finset V) (y : Ω → V → ℝ) (f : Ω → ℝ) :=
  ∀ z, f z ≠ 0 → ∃ i, i ∉ W ∧ y z i = -1

theorem toggle_character (y : V → ℝ) (a : V → Bool) (i : V) (hi : y i = -1) :
    character y (toggle i a) = -character y a := by
  unfold character
  rw [← mul_prod_erase _ _ (mem_univ i), ← mul_prod_erase univ
    (fun j => if a j then y j else 1) (mem_univ i)]
  have h :
      (∏ j ∈ univ.erase i, if toggle i a j then y j else 1) =
      ∏ j ∈ univ.erase i, if a j then y j else 1 := by
    apply prod_congr rfl
    intro j hj
    simp [toggle, (mem_erase.mp hj).1]
  rw [h]
  cases ha : a i <;> simp [hi, toggle, ha]

/-- In particular Q may indicate one class of shores agreeing on W. -/
theorem cancel (W : Finset V) (y : Ω → V → ℝ) (f : Ω → ℝ)
    (hf : supported W y f) (Q : (V → Bool) → ℝ)
    (hQ : ∀ i, i ∉ W → ∀ a, Q (toggle i a) = Q a) :
    ∑ a, Q a * coeff y f a = 0 := by
  unfold coeff
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_eq_zero
  intro z _
  by_cases hz : f z = 0
  · simp [hz]
  obtain ⟨i, hi, hneg⟩ := hf z hz
  have inv : Function.Involutive (toggle i) := by
    intro a
    funext j
    by_cases hji : j = i <;> simp [toggle, hji]
  let e : (V → Bool) ≃ (V → Bool) := ⟨toggle i, toggle i, inv, inv⟩
  let g := fun a => Q a * (f z * character (y z) a)
  have neg : ∀ a, g (e a) = -g a := by
    intro a
    change Q (toggle i a) * (f z * character (y z) (toggle i a)) = -g a
    rw [hQ i hi, toggle_character _ _ _ hneg, mul_neg, mul_neg]
  have eq := e.sum_comp g
  simp_rw [neg, sum_neg_distrib] at eq
  change ∑ a, g a = 0
  linarith

/-- Keep a connected component of the allowed shores.  A class with
one kept member contributes its entire nonzero mass to the component. -/
theorem component_cancel (W : Finset V) (y : Ω → V → ℝ) (f : Ω → ℝ)
    (hf : supported W y f) (live R : (V → Bool) → Prop) [DecidablePred R]
    (nz : ∀ a, coeff y f a ≠ 0 → live a)
    (closed : ∀ a b, live a → live b → (∀ i ∈ W, a i = b i) → R b → R a) :
    ∑ a, (if R a then (1:ℝ) else 0) * coeff y f a = 0 := by
  classical
  let Q := fun a : V → Bool => ∃ b, live b ∧ R b ∧ ∀ i ∈ W, a i = b i
  have invariant : ∀ i, i ∉ W → ∀ a,
      (if Q (toggle i a) then (1:ℝ) else 0) = if Q a then 1 else 0 := by
    intro i hi a
    have h : ∀ j ∈ W, toggle i a j = a j := by
      intro j hj
      have ne : j ≠ i := fun hj' => hi (hj' ▸ hj)
      simp [toggle, ne]
    have he : Q (toggle i a) ↔ Q a := by
      constructor
      · rintro ⟨b, hb, hr, hs⟩
        exact ⟨b, hb, hr, fun j hj => (h j hj).symm.trans (hs j hj)⟩
      · rintro ⟨b, hb, hr, hs⟩
        exact ⟨b, hb, hr, fun j hj => (h j hj).trans (hs j hj)⟩
    simp [he]
  refine Eq.trans ?_ (cancel W y f hf (fun a => if Q a then 1 else 0) invariant)
  apply sum_congr rfl
  intro a _
  by_cases hz : coeff y f a = 0
  · simp [hz]
  have he : Q a ↔ R a := by
    constructor
    · rintro ⟨b, hb, hr, hs⟩
      exact closed a b (nz a hz) hb hs hr
    · exact fun hr => ⟨a, nz a hz, hr, fun _ _ => rfl⟩
  simp [he]

/-- The endpoint imbalance forces the terminal state into every closed
set of kept shores containing the initial state. -/
theorem terminal (W : J → Finset V) (y : Ω → V → ℝ) (f : J → Ω → ℝ)
    (hf : ∀ j, supported (W j) y (f j))
    (live R : (V → Bool) → Prop) [DecidablePred R]
    (nz : ∀ j a, coeff y (f j) a ≠ 0 → live a)
    (closed : ∀ j a b, live a → live b → (∀ i ∈ W j, a i = b i) → R b → R a)
    (start finish : V → Bool) (c : ℝ) (hc : c ≠ 0) (hs : R start)
    (flux : ∀ a, (∑ j, coeff y (f j) a) =
        (if a = finish then c else 0) - (if a = start then c else 0)) :
    R finish := by
  classical
  have h : ∑ j, ∑ a, (if R a then (1:ℝ) else 0) * coeff y (f j) a = 0 :=
    sum_eq_zero fun j _ => component_cancel _ _ _ (hf j) _ _ (nz j) (closed j)
  rw [sum_comm] at h
  simp_rw [← mul_sum, flux, mul_sub, sum_sub_distrib] at h
  by_contra hn
  simp [mul_ite, hn, hs, hc] at h

def sizeOn (W : Finset V) (a : V → Bool) : ℕ :=
  (W.filter fun i => a i = true).card

def other (a : V → Bool) : ℕ :=
  (univ.filter fun i => a i ≠ true).card

def test (W : Finset V) (s : ℕ) (a : V → Bool) : ℝ :=
  if sizeOn W a < s then 1 else 0

theorem local_cancel (W : Finset V) (s : ℕ) (y : Ω → V → ℝ) (f : Ω → ℝ)
    (hf : supported W y f) : ∑ a, test W s a * coeff y f a = 0 := by
  apply cancel W y f hf
  intro i hi a
  have he : W.filter (fun j => toggle i a j = true) =
      W.filter (fun j => a j = true) := by
    apply filter_congr
    intro j hj
    have hji : j ≠ i := fun h => hi (h ▸ hj)
    simp [toggle, hji]
  simp [test, sizeOn, he]

/-- The two tests can disagree only if both shores have at least s vertices. -/
theorem both_large (W : Finset V) (s : ℕ) (a : V → Bool)
    (hw : 2*s ≤ W.card+1) (hd : test W s a ≠ test univ s a) :
    s ≤ sizeOn univ a ∧ s ≤ other a := by
  have le : sizeOn W a ≤ sizeOn univ a := by
    apply card_le_card
    intro j hj
    exact mem_filter.mpr ⟨mem_univ j, (mem_filter.mp hj).2⟩
  have sub : W ⊆ (W.filter fun i => a i = true) ∪ (univ.filter fun i => a i ≠ true) := by
    intro j hj
    by_cases h : a j = true
    · exact mem_union_left _ (mem_filter.mpr ⟨hj, h⟩)
    · exact mem_union_right _ (mem_filter.mpr ⟨mem_univ j, h⟩)
  have wc : W.card ≤ sizeOn W a + other a :=
    (card_le_card sub).trans (card_union_le _ _)
  unfold test at hd
  split at hd <;> split at hd <;> first | contradiction | omega

/-- Nonzero value of the common test forces a cut with two large shores. -/
theorem witness (W : J → Finset V) (s : ℕ) (y : Ω → V → ℝ) (f : J → Ω → ℝ)
    (hw : ∀ j, 2*s ≤ (W j).card+1) (hf : ∀ j, supported (W j) y (f j))
    (hnz : ∑ j, ∑ a, test univ s a * coeff y (f j) a ≠ 0) :
    ∃ j a, s ≤ sizeOn univ a ∧ s ≤ other a ∧ coeff y (f j) a ≠ 0 := by
  by_contra! bad
  apply hnz
  apply sum_eq_zero
  intro j _
  rw [← local_cancel (W j) s y (f j) (hf j)]
  apply sum_congr rfl
  intro a _
  by_cases h : test (W j) s a = test univ s a
  · rw [h]
  obtain ⟨hl, hr⟩ := both_large _ _ _ (hw j) h
  rw [bad j a hl hr, mul_zero, mul_zero]

end
end ClusterShore
