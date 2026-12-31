import Mathlib.LinearAlgebra.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/- Widths of a triangular lift after tightening both bounds at every gate.
The finite upper estimates apply to all suffix choices in the given box. -/
namespace Tightened

abbrev V (n : ℕ) := Fin n → ℝ
abbrev Rows (n : ℕ) := Fin n → V n →ₗ[ℝ] ℝ
variable {n : ℕ} {A : Rows n} {c B N l : V n} {d : ℝ}

def Later (N : V n) (i : Fin n) (z : V n) :=
  ∀ j, i < j → 0 ≤ z j ∧ z j ≤ N j

def Fits (A : Rows n) (N b : V n) :=
  ∀ i z, Later N i z → 0 ≤ b i + A i z ∧ b i + A i z ≤ N i

def Inside (A : Rows n) (b x : V n) :=
  ∀ i, 0 ≤ x i ∧ x i ≤ b i + A i x

structure Pad (A : Rows n) (c B N l : V n) (d : ℝ) : Prop where
  nonneg : ∀ i, 0 ≤ c i
  positive : 0 ≤ d
  small : d ≤ 1
  radius : ∀ i, 0 ≤ B i
  bound : ∀ i z, Later N i z → |A i z| ≤ B i
  cost : ∀ i, 2 * B i + |l i| + 1 ≤ d * c i
  size : ∀ i, c i + 2 * B i + |l i| ≤ N i

theorem boxed {b x : V n} (fits : Fits A N b) (hx : Inside A b x) :
    ∀ i, 0 ≤ x i ∧ x i ≤ N i := by
  have aux : ∀ k : ℕ, ∀ i : Fin n, n ≤ k + i.val → 0 ≤ x i ∧ x i ≤ N i := by
    intro k
    induction k with
    | zero => intro i hi; omega
    | succ k ih =>
      intro i hi
      have hh : Later N i x := fun j hj => ih j (by omega)
      exact ⟨(hx i).1, (hx i).2.trans (fits i x hh).2⟩
  exact fun i => aux n i (by omega)

theorem unscaled (h : Pad A c B N l d) : Fits A N c := by
  intro i z hz
  obtain ⟨hl, hu⟩ := abs_le.mp (h.bound i z hz)
  have hc := mul_le_of_le_one_left (h.nonneg i) h.small
  constructor <;> linarith [h.cost i, h.size i, h.radius i, abs_nonneg (l i)]

/-- Any column in a copy scaled in [0,1] fits the same box. -/
theorem scaled {s : ℝ} {x : V n} (h : Pad A c B N l d) (hs : s ≤ 1)
    (hx : Inside A (fun i => s * c i) x) : ∀ i, 0 ≤ x i ∧ x i ≤ N i := by
  apply boxed (unscaled h)
  intro i
  exact ⟨(hx i).1, (hx i).2.trans
    (add_le_add (mul_le_of_le_one_left (h.nonneg i) hs) le_rfl)⟩

noncomputable def cap (A : Rows n) (c p q : V n) (t : ℝ) (i : Fin n) :=
  t * c i + A i p - p i - q i

theorem shift (p q z : V n) (t : ℝ) :
    (∀ i, p i ≤ z i ∧ q i ≤ t * c i + A i z - z i) ↔
      Inside A (cap A c p q t) (z - p) := by
  unfold Inside cap
  simp only [Pi.sub_apply, map_sub]
  exact ⟨fun h i => ⟨by linarith [(h i).1], by linarith [(h i).2]⟩,
         fun h i => ⟨by linarith [(h i).1], by linarith [(h i).2]⟩⟩

/-- p and q are the respective lower and upper slack minima. It suffices
to bound them at a single low-scale column x. The current scale t is higher.
The readout adjustment r can be zero or l. -/
theorem afterMinima (h : Pad A c B N l d) {s t : ℝ} {x p q r : V n}
    (ht : t ≤ 1) (gap : d ≤ t - s)
    (low : Inside A (fun i => s * c i) x)
    (hp : ∀ i, 0 ≤ p i ∧ p i ≤ x i)
    (hq : ∀ i, 0 ≤ q i ∧ q i ≤ s * c i + A i x - x i)
    (hr : ∀ i, |r i| ≤ |l i|) :
    Fits A N (cap A c p q t - r) := by
  have lowBox := scaled h (show s ≤ 1 by linarith [h.positive]) low
  intro i z hz
  have bp : Later N i p := fun j _ => ⟨(hp j).1, (hp j).2.trans (lowBox j).2⟩
  have bx : Later N i (x - p) := by
    intro j _
    simp only [Pi.sub_apply]
    exact ⟨sub_nonneg.mpr (hp j).2, by linarith [(lowBox j).2, (hp j).1]⟩
  have hx := (abs_le.mp (h.bound i _ bx)).2
  rw [map_sub] at hx
  obtain ⟨rz, rs⟩ := abs_le.mp (hr i)
  obtain ⟨zl, zu⟩ := abs_le.mp (h.bound i z hz)
  have ap := (abs_le.mp (h.bound i _ bp)).2
  have lower := mul_le_mul_of_nonneg_right gap (h.nonneg i)
  have upper := mul_le_of_le_one_left (h.nonneg i) ht
  simp only [Pi.sub_apply, cap]
  constructor
  · linarith [(hq i).2, (hp i).2, h.cost i]
  · linarith [(hp i).1, (hq i).1, h.size i]

theorem eitherCopy (a lo hi d : ℝ) (spread : 2*d ≤ hi - lo) :
    d ≤ a - lo ∨ d ≤ (1-a) - (1-hi) := by
  by_cases h : d ≤ a - lo
  · exact Or.inl h
  · exact Or.inr (by linarith)

theorem opposite (a b M t u v : ℝ) (hm : 0 ≤ M) (ht : 0 ≤ t) (ht' : t ≤ 1)
    (hu : 1 ≤ u) (hv : 1 ≤ v)
    (ha : M * (1-t) * u ≤ a) (hb : M * t * v ≤ b) : M ≤ a + b := by
  have h₁ := mul_le_mul_of_nonneg_left hu (mul_nonneg hm (sub_nonneg.mpr ht'))
  have h₂ := mul_le_mul_of_nonneg_left hv (mul_nonneg hm ht)
  linarith

#print axioms boxed
#print axioms unscaled
#print axioms scaled
#print axioms shift
#print axioms afterMinima
#print axioms eitherCopy
#print axioms opposite
end Tightened

namespace Tightened
open Finset

variable {n : ℕ} {A : Rows n} {b N : V n}

/-- The upper width at each step depends only on later coordinates. -/
def Suffix (A : Rows n) :=
  ∀ i x y, (∀ j, i < j → x j = y j) → A i x = A i y

/-- Choose a maximizing endpoint at every step for given signed preactivations. -/
theorem ends (order : Suffix A) (fit : Fits A N b) (u : V n) :
    ∃ x, Inside A b x ∧
         ∀ i, x i * u i = (b i + A i x) * max 0 (u i) := by
  have go : ∀ k : ℕ, k ≤ n → ∃ x : V n, ∀ i : Fin n, n ≤ k + i.val →
      (0 ≤ x i ∧ x i ≤ N i ∧ x i ≤ b i + A i x) ∧
      x i * u i = (b i + A i x) * max 0 (u i) := by
    intro k
    induction k with
    | zero => exact fun _ => ⟨0, fun i hi => by omega⟩
    | succ k ih =>
      intro hk
      obtain ⟨y, hy⟩ := ih (by omega)
      let j : Fin n := ⟨n - (k+1), by omega⟩
      have index : j.val = n - (k+1) := rfl
      have box : Later N j y := by
        intro i h
        have t := (hy i (by omega)).1
        exact ⟨t.1, t.2.1⟩
      obtain ⟨lo, hi⟩ := fit j y box
      let z := if 0 ≤ u j then b j + A j y else 0
      let x : V n := fun i => if i = j then z else y i
      have rest (i : Fin n) (h : j < i) : x i = y i := if_neg (ne_of_gt h)
      refine ⟨x, ?_⟩
      intro i hi'
      have hji : j ≤ i := by omega
      rw [order i x y (fun r hr => rest r (lt_of_le_of_lt hji hr))]
      rcases hji.eq_or_lt with hj | hj
      · subst i
        rw [show x j = z from if_pos rfl]
        by_cases hz : 0 ≤ u j
        · rw [show z = b j + A j y from if_pos hz, max_eq_right hz]
          exact ⟨⟨lo, hi, le_rfl⟩, rfl⟩
        · rw [show z = 0 from if_neg hz, max_eq_left (le_of_not_ge hz), zero_mul, mul_zero]
          exact ⟨⟨le_rfl, lo.trans hi, lo⟩, rfl⟩
      · rw [rest i hj]
        exact hy i (by omega)
  obtain ⟨x,h⟩ := go n le_rfl
  exact ⟨x, fun i => ⟨(h i (by omega)).1.1, (h i (by omega)).1.2.2⟩,
            fun i => (h i (by omega)).2⟩

def Attains (A : Rows n) (b : V n) (price : V n → ℝ) (v : ℝ) :=
  (∀ x, Inside A b x → price x ≤ v) ∧ (∃ x, Inside A b x ∧ price x = v)

/-- The balance equation is the collected coefficient identity for the
forward gates at the given price. It is independent of the capacities. -/
theorem support (order : Suffix A) (fit : Fits A N b) (u : V n) (price : V n → ℝ)
    (bal : ∀ x, price x + ∑ i, A i x * max 0 (u i) = ∑ i, x i * u i) :
    Attains A b price (∑ i, b i * max 0 (u i)) := by
  constructor
  · intro x hx
    have up : (∑ i, x i * u i) ≤ ∑ i, (b i + A i x) * max 0 (u i) := by
      apply sum_le_sum
      intro i _
      exact (mul_le_mul_of_nonneg_left (le_max_right _ _) (hx i).1).trans
        (mul_le_mul_of_nonneg_right (hx i).2 (le_max_left _ _))
    simp only [add_mul, sum_add_distrib] at up
    linarith [bal x]
  · obtain ⟨x, hx, hx'⟩ := ends order fit u
    refine ⟨x, hx, ?_⟩
    have H := bal x
    simp only [hx', add_mul, sum_add_distrib] at H
    linarith

/-- At a fixed column in the higher copy the tightened lift, after
translating the lower bounds, and its correction realize both supports. -/
theorem survives {c B l : V n} {d s t : ℝ} {x p q : V n}
    (order : Suffix A) (h : Pad A c B N l d)
    (ht : t ≤ 1) (gap : d ≤ t - s)
    (low : Inside A (fun i => s * c i) x)
    (hp : ∀ i, 0 ≤ p i ∧ p i ≤ x i)
    (hq : ∀ i, 0 ≤ q i ∧ q i ≤ s * c i + A i x - x i)
    (u : V n) (price : V n → ℝ)
    (bal : ∀ y, price y + ∑ i, A i y * max 0 (u i) = ∑ i, y i * u i) :
    ∃ v w, Attains A (cap A c p q t) price v ∧
      Attains A (cap A c p q t - l) price w ∧
      v - w = ∑ i, l i * max 0 (u i) := by
  have fit := afterMinima (r := (0 : V n)) h ht gap low hp hq
    (fun i => by simp)
  rw [sub_zero] at fit
  have alt := afterMinima (r := l) h ht gap low hp hq (fun _ => le_rfl)
  refine ⟨_, _, support order fit u price bal, support order alt u price bal, ?_⟩
  simp only [Pi.sub_apply, sub_mul, sum_sub_distrib, sub_sub_cancel]

#print axioms ends
#print axioms support
#print axioms survives
end Tightened
