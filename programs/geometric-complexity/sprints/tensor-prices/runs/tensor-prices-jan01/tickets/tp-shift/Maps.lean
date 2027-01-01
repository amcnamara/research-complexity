import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- From available moments on a finite sign set to exact two-sided nonnegative maps.
   In the application K x y = x · y, w x = v · x, q = v · v. -/
namespace ShiftMaps
noncomputable section
variable {W : Type} [Fintype W] {K : W → W → ℝ} {w : W → ℝ}
variable {β c a h q : ℝ}

/-- A nonnegative measure of mass d and vector moment b v, tested against
    the words and v. The convex-hull argument is supplied separately. -/
def Available (K : W → W → ℝ) (w : W → ℝ) (q β : ℝ) : Prop :=
  ∀ d b : ℝ, 0 < b → β*b ≤ d → d ≤ b →
    ∃ g : W → ℝ, (∀ i, 0 ≤ g i) ∧ (∑ i, g i) = d ∧
      (∀ y, (∑ i, g i * K i y) = b * w y) ∧ (∑ i, g i * w i) = b*q

theorem addAtom (av : Available K w q β)
    (x : W) (d b : ℝ) (hb : 0 < b) (lo : β*b ≤ d) (hi : d ≤ b) :
    ∃ g : W → ℝ, (∀ i, 0 ≤ g i) ∧ (∑ i, g i) = 1+d ∧
      (∀ y, (∑ i, g i * K i y) = K x y + b * w y) ∧
      (∑ i, g i * w i) = w x + b*q := by
  classical
  obtain ⟨g,hg,hm,hk,hw⟩ := av d b hb lo hi
  refine ⟨fun i => (if x = i then 1 else 0) + g i, ?_, ?_, ?_, ?_⟩
  · intro i
    exact add_nonneg (by split <;> simp) (hg i)
  · simp [Finset.sum_add_distrib, hm]
  · intro y
    simp [add_mul, ite_mul, Finset.sum_add_distrib, hk]
  · simp [add_mul, ite_mul, Finset.sum_add_distrib, hw]

def mass (c h a q s : ℝ) := (c+h-a*s) / (c*(1+a)+a^2*q)

theorem massBounds (hc : 2 ≤ c) (ha : 0 < a) (hq : 0 ≤ q)
    (hh : h = 2*c*a+a^2*q) (hb : β*(2+h) ≤ 1) (hβ : 0 ≤ β)
    {s : ℝ} (hs : 0 ≤ s) (hs' : s ≤ 1) :
    0 < a*mass c h a q s ∧ β*(a*mass c h a q s) ≤ mass c h a q s - 1 ∧
    mass c h a q s - 1 ≤ a*mass c h a q s := by
  have hc0 : 0 < c := by linarith
  have hh' : a*s ≤ h := by nlinarith [mul_nonneg (sq_nonneg a) hq]
  have hh0 : 0 ≤ h := (mul_nonneg ha.le hs).trans hh'
  have de : 0 < c*(1+a)+a^2*q := by positivity
  have ma : 0 < c+h-a*s := by linarith
  have lo : β*(c+h-a*s) ≤ c-s := by
    have he : c+h-a*s ≤ (2+h)*(c-s) := by
      nlinarith [mul_nonneg ha.le hs, mul_nonneg hh0 (show 0 ≤ c-s-1 by linarith)]
    calc
      _ ≤ β*((2+h)*(c-s)) := mul_le_mul_of_nonneg_left he hβ
      _ ≤ c-s := by
        rw [← mul_assoc]
        exact mul_le_of_le_one_left (by linarith) hb
  unfold mass
  refine ⟨mul_pos ha (div_pos ma de), ?_, ?_⟩
  · field_simp
    apply div_le_div_of_nonneg_right _ de.le
    nlinarith only [mul_le_mul_of_nonneg_left lo ha.le, hh]
  · field_simp
    apply div_le_div_of_nonneg_right _ de.le
    nlinarith only [mul_le_mul_of_nonneg_left (show c-s ≤ c+h-a*s by linarith) ha.le, hh]


/-- One exact step, allowing the original H_c to have zero entries. -/
theorem step (av : Available K w q β) (symm : ∀ x y, K x y = K y x)
    (hw : ∀ x, 0 ≤ w x ∧ w x ≤ 1)
    (hc : 2 ≤ c) (ha : 0 < a) (hq : 0 ≤ q) (hh : h = 2*c*a+a^2*q)
    (hb : β*(2+h) ≤ 1) (hβ : 0 ≤ β) :
    ∃ U V : W → W → ℝ, (∀ x i, 0 ≤ U x i) ∧ (∀ y j, 0 ≤ V y j) ∧
      ∀ x y, (∑ j, V y j * (∑ i, U x i * (c + K i j))) = c+h+K x y := by
  have hc0 : 0 < c := by linarith
  have hh0 : 0 ≤ h := by rw [hh]; positivity
  have small : β ≤ 1/2 := by nlinarith [mul_nonneg hβ hh0]
  have lm (x : W) : β*a ≤ a*(1-w x/c) := by
    have he : w x / c ≤ 1/2 := (div_le_iff₀ hc0).mpr (by linarith [(hw x).2])
    rw [mul_comm β]
    exact mul_le_mul_of_nonneg_left (by linarith) ha.le
  have um (x : W) : a*(1-w x/c) ≤ a :=
    mul_le_of_le_one_right ha.le (sub_le_self _ (div_nonneg (hw x).1 hc0.le))
  choose U hu hm hk _ using fun x => addAtom av x _ _ ha (lm x) (um x)
  have mb (y : W) := massBounds hc ha hq hh hb hβ (hw y).1 (hw y).2
  choose V hv hn hl hwv using fun y =>
    addAtom av y _ _ (mb y).1 (mb y).2.1 (mb y).2.2
  refine ⟨U,V,hu,hv,?_⟩
  intro x y
  have row (j : W) :
      (∑ i, U x i * (c + K i j)) = ((1+a)*c - a*w x) + K j x + a*w j := by
    simp only [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, hm, hk]
    rw [symm x j]
    field_simp
    ring
  simp only [row]
  simp only [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, hl, hn,
    show ∀ j, V y j * (a*w j) = a*(V y j*w j) from fun j => by ring,
    ← Finset.mul_sum, hwv]
  rw [symm y x]
  have de : 0 < c*(1+a)+a^2*q := by positivity
  have em : mass c h a q (w y) * (c*(1+a)+a^2*q) = c+h-a*w y :=
    div_mul_cancel₀ _ de.ne'
  linarith only [em]

#print axioms massBounds
#print axioms step

end
end ShiftMaps
