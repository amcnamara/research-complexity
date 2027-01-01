import Mathlib.Data.Real.Basic
import Mathlib.Data.Set.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectCarrier

variable {I : Type*}

noncomputable def bit (S : Set I) (i : I) : ℝ := by
  classical
  exact if i ∈ S then 1 else 0

def supported (S : Set I) (s : I → ℝ) : Prop := ∀ i, i ∉ S → s i = 0

-- The accepted predicate may depend on an arbitrary fixed word slope.
-- The hypotheses give soundness on the carrier and a bounded accepted witness.
theorem upperCut (E accepted : (I → ℝ) → Prop) (S : Set I) (pass : Prop)
    (M : ℝ) (hn : ∀ s, E s → ∀ i, 0 ≤ s i)
    (sound : ∀ s, E s → supported S s → accepted s → pass)
    (witness : pass → ∃ s, E s ∧ supported S s ∧ accepted s ∧ ∀ i, s i ≤ M) :
    (∃ s, E s ∧ (∀ i, s i ≤ M * bit S i) ∧ accepted s) ↔ pass := by
  constructor
  · rintro ⟨s, es, h, a⟩
    apply sound s es _ a
    intro i hi
    have h' := h i
    simp [bit, hi] at h'
    exact le_antisymm h' (hn s es i)
  · intro p
    obtain ⟨s, es, hs, a, h⟩ := witness p
    refine ⟨s, es, ?_, a⟩
    intro i
    by_cases hi : i ∈ S
    · simpa [bit, hi] using h i
    · simp [bit, hi, hs i hi]

theorem lowerCut (T : (I → ℝ) → Prop) (s t : I → ℝ) (α : ℝ)
    (ha : 0 < α) (ht : T t)
    (up : ∀ x y, T x → (∀ i, x i ≤ y i) → (∀ i, y i ≤ 1) → T y)
    (box : ∀ i, 0 ≤ t i ∧ t i ≤ 1) (h : ∀ i, α * t i ≤ s i) :
    (∀ i, 0 ≤ s i) ∧ T (bit {i | 0 < s i}) := by
  refine ⟨fun i => (mul_nonneg ha.le (box i).1).trans (h i), up _ _ ht ?_ ?_⟩
  · intro i
    by_cases hi : 0 < s i
    · simpa [bit, hi] using (box i).2
    · have hh : t i ≤ 0 := by
        by_contra! hp
        exact hi ((mul_pos ha hp).trans_le (h i))
      simpa [bit, hi] using hh
  · intro i
    unfold bit
    split <;> simp

theorem translateZero (a b γ : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hg : 0 < γ) :
    a + γ*b = 0 ↔ a = 0 ∧ b = 0 := by
  constructor
  · intro h
    have hp := mul_nonneg hg.le hb
    have hb' : γ*b = 0 := by linarith
    exact ⟨by linarith, (mul_eq_zero.mp hb').resolve_left hg.ne'⟩
  · rintro ⟨rfl, rfl⟩
    simp

theorem contract (z q δ : ℝ) (h : δ < 1) :
    (1-δ) * (z + δ/(1-δ) * (z-q)) + δ*q = z := by
  rw [mul_add, ← mul_assoc, mul_div_cancel₀ _ (sub_ne_zero.mpr (ne_of_gt h))]
  ring

-- A pair of columns with distinct ratios certifies independence of the
-- two forms restricted to the direction space.
theorem kernels (a b c d x y : ℝ) (hd : a*d ≠ b*c)
    (hu : a*x+b*y = 0) (hv : c*x+d*y = 0) : x = 0 ∧ y = 0 := by
  have h : a*d-b*c ≠ 0 := sub_ne_zero.mpr hd
  have hx : (a*d-b*c)*x = 0 := by linarith [congrArg (d * ·) hu, congrArg (b * ·) hv]
  have hy : (a*d-b*c)*y = 0 := by linarith [congrArg (a * ·) hv, congrArg (c * ·) hu]
  exact ⟨(mul_eq_zero.mp hx).resolve_left h, (mul_eq_zero.mp hy).resolve_left h⟩

theorem imageSection {X Y : Type*} (L : Set X) (π : X → Y) (u : X → ℝ)
    (v : Y → ℝ) (h : ∀ x, v (π x) = u x) :
    π '' (L ∩ {x | u x = 0}) = (π '' L) ∩ {y | v y = 0} := by
  ext y
  constructor
  · rintro ⟨x, ⟨hx, hz⟩, rfl⟩
    exact ⟨⟨x, hx, rfl⟩, (h x).trans hz⟩
  · rintro ⟨⟨x, hx, rfl⟩, hz⟩
    exact ⟨x, ⟨hx, (h x).symm.trans hz⟩, rfl⟩

theorem crop (a b t : ℝ) (ha : 0 ≤ a) (hb : -1 ≤ b) (ht : 0 ≤ t) (ht' : t ≤ 1) :
    -t ≤ (1-t)*a + t*b := by
  have h := add_le_add (mul_nonneg (sub_nonneg.mpr ht') ha)
    (mul_le_mul_of_nonneg_left hb ht)
  linarith

theorem splitWeight (x y a t : ℝ) (ha : 0 ≤ a) (ht : a < t) :
    0 ≤ (t-a)/t ∧ 0 ≤ a/t ∧ (t-a)/t+a/t = 1 ∧
      (1-a)*x+a*y = (1-t)*x+t*(((t-a)/t)*x+(a/t)*y) := by
  have h := (ha.trans_lt ht).ne'
  refine ⟨div_nonneg (sub_nonneg.mpr ht.le) (ha.trans ht.le),
    div_nonneg ha (ha.trans ht.le), ?_, ?_⟩
  · rw [← add_div, sub_add_cancel, div_self h]
  rw [mul_add t, ← mul_assoc, ← mul_assoc t, mul_div_cancel₀ _ h, mul_div_cancel₀ _ h]
  ring

#print axioms upperCut
#print axioms lowerCut
#print axioms translateZero
#print axioms contract
#print axioms kernels
#print axioms imageSection
#print axioms crop
#print axioms splitWeight
end DirectCarrier
