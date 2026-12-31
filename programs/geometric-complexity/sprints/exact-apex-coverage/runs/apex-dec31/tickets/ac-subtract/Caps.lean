import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Sections have downward depth relative to the top point of P.  The
   horizontal norm in the application is the sum norm. -/
namespace ApexCap

section Sections
variable {E : Type*} [NormedAddCommGroup E]

def residual (P : ℝ → Set E) (C : Set E) (t : ℝ) : Set E :=
  {x | x ∈ P t ∧ ∃ c ∈ C, x - c ∈ P (t-1)}

def coneAt (B t : ℝ) : Set E := {x | 0 ≤ t ∧ ‖x‖ ≤ t * B}

theorem from_sandwich (P : ℝ → Set E) (M B t : ℝ)
    (outer : ∀ u, P u ⊆ coneAt B u)
    (inner : ∀ u, u ≤ M → coneAt B u ⊆ P u)
    (ht : t ≤ M) : P t = coneAt B t :=
  Set.Subset.antisymm (outer t) (inner t ht)

theorem cone_add {B u v : ℝ} {x y : E} (h : x ∈ coneAt B u) (k : y ∈ coneAt B v) :
    x + y ∈ coneAt B (u+v) := by
  refine ⟨add_nonneg h.1 k.1, ?_⟩
  rw [add_mul]
  exact (norm_add_le x y).trans (add_le_add h.2 k.2)

theorem cap (P : ℝ → Set E) (C : Set E) (M B t : ℝ)
    (base : ∀ c ∈ C, ‖c‖ ≤ B)
    (shape : ∀ u, u ≤ M → P u = coneAt B u)
    (ht : t ≤ M) (x : E) :
    x ∈ residual P C t ↔ 1 ≤ t ∧ ∃ c ∈ C, ‖x - c‖ ≤ (t-1) * B := by
  change x ∈ P t ∧ (∃ c ∈ C, x - c ∈ P (t-1)) ↔ _
  rw [shape t ht, shape (t-1) (by linarith)]
  constructor
  · rintro ⟨_, c, hc, h, k⟩
    exact ⟨by linarith, c, hc, k⟩
  · rintro ⟨h, c, hc, k⟩
    have hxc : x-c ∈ coneAt B (t-1) := ⟨by linarith, k⟩
    have hcone : c ∈ coneAt B 1 := ⟨by norm_num, by simpa using base c hc⟩
    have join := cone_add hxc hcone
    rw [sub_add_cancel, sub_add_cancel] at join
    exact ⟨join, c, hc, hxc⟩

theorem residual_top (P : ℝ → Set E) (C : Set E) (M B : ℝ)
    (base : ∀ c ∈ C, ‖c‖ ≤ B) (shape : ∀ u, u ≤ M → P u = coneAt B u)
    (big : 1 ≤ M) : residual P C 1 = C := by
  ext x
  rw [cap P C M B 1 base shape big]
  simp [sub_eq_zero]

/-- A point of P+C in the indicated range is in Q+{e}.
    The entire inclusion Q+K ⊆ P+C uses convexity separately. -/
theorem via_apex (P : ℝ → Set E) (C : Set E) (M B t : ℝ)
    (base : ∀ c ∈ C, ‖c‖ ≤ B) (shape : ∀ u, u ≤ M → P u = coneAt B u)
    (room : t + 1 ≤ M) (x c : E) (hx : x ∈ P t) (hc : c ∈ C) :
    x+c ∈ residual P C (t+1) := by
  rw [shape t (by linarith)] at hx
  rw [cap P C M B (t+1) base shape room]
  exact ⟨by linarith [hx.1], c, hc, by simpa using hx.2⟩

end Sections

theorem mask (a m d u : ℝ) (hm : 0 < m) (hd : 1 ≤ d)
    (region : a ≤ 2*d*m) (coord : u = a ∨ -m ≤ u) :
    3*a < max a (10*d*m) + u ∧ 3*a < max a (10*d*m) := by
  have dm := mul_le_mul_of_nonneg_right hd hm.le
  have dom := le_max_right a (10*d*m)
  rcases coord with rfl | hu <;> constructor <;> linarith

/-- The lower bound for the positive slot at one maximum when the
    negative slots are the prescribed offsets. -/
theorem slot_bound (l r x y f g : ℝ) (a : l+f ≤ x) (b : r+g ≤ y) :
    max l r + (f+g) ≤ max (x+g) (y+f) := by
  rcases le_total l r with h | h
  · rw [max_eq_right h]
    exact le_trans (by linarith : r+(f+g) ≤ y+f) (le_max_right _ _)
  · rw [max_eq_left h]
    exact le_trans (by linarith : l+(f+g) ≤ x+g) (le_max_left _ _)

theorem slot_eq (l r f g : ℝ) :
    max (l+f+g) (r+g+f) = max l r + (f+g) := by
  apply le_antisymm _ (slot_bound l r (l+f) (r+g) f g le_rfl le_rfl)
  exact max_le (by linarith [le_max_left l r]) (by linarith [le_max_right l r])

theorem defect (p q p' q' z b k : ℝ) (pos : p' = p+z) (neg : q+z ≤ q') :
    p' + b - (q' + k) ≤ p + b - (q + k) := by linarith

theorem shear_box (u v : ℝ) (a : |u| ≤ 1) (b : |v| ≤ 1) :
    |(v - 2*u)/3| ≤ 1 := by
  rw [abs_le] at *
  constructor <;> linarith

theorem shear_dense (c : ℝ) (h : 0 ≤ c) : -c - 2 ≠ 0 := by linarith

theorem fraction (E M δ : ℝ) (d : 0 ≤ δ) (h : 0 ≤ E) (large : E+1 ≤ M*δ) :
    (1-δ)*(M+E) ≤ M-1 := by nlinarith

#print axioms from_sandwich
#print axioms cone_add
#print axioms cap
#print axioms residual_top
#print axioms via_apex
#print axioms mask
#print axioms slot_bound
#print axioms slot_eq
#print axioms defect
#print axioms shear_box
#print axioms shear_dense
#print axioms fraction
end ApexCap
