import Mixtures

/-! Uniform overlap bound priced by absolute discrepancy on intersections. -/

noncomputable section
namespace AffineUnion
open Finset
open scoped Classical

def T (y : ℝ) : ℕ → ℝ
  | 0 => 1
  | 1 => y
  | j+2 => 2 * y * T y (j+1) - T y j

lemma invariant (y : ℝ) (j : ℕ) :
    (T y (j+1) - y*T y j)^2 + (1-y^2)*(T y j)^2 = 1-y^2 := by
  induction j with
  | zero => simp [T]
  | succ j ih =>
    rw [T]
    linarith only [ih]

lemma oscillation {y : ℝ} (l : -1 < y) (u : y < 1) (j : ℕ) : |T y j| ≤ 1 := by
  have h : 0 < 1 - y^2 := by nlinarith [mul_pos (sub_pos.mpr u) (sub_pos.mpr l)]
  have sq : (T y j)^2 ≤ 1 := by
    apply le_of_mul_le_mul_left _ h
    linarith only [invariant y j, sq_nonneg (T y (j+1) - y*T y j)]
  exact abs_le.mpr ⟨by nlinarith,by nlinarith⟩

lemma growth {r : ℝ} (hr : 0 ≤ r) (j : ℕ) :
    1 + (j:ℝ)^2*r ≤ T (1+r) j ∧
    (2*(j:ℝ)+1)*r ≤ T (1+r) (j+1) - T (1+r) j := by
  induction j with
  | zero => simp [T]
  | succ j ih =>
    have low : 1 + ((j:ℝ)+1)^2*r ≤ T (1+r) (j+1) := by
      linarith only [ih.1,ih.2]
    have base : 1 ≤ T (1+r) (j+1) :=
      le_trans (le_add_of_nonneg_right (by positivity)) low
    push_cast
    refine ⟨low,?_⟩
    rw [T]
    linarith only [ih.2,mul_le_mul_of_nonneg_left base hr]

variable {X : Type} {B : ℕ}
def hit (A : Fin B → X → ℝ) (x : X) : ℝ := if ∃ i, A i x = 1 then 1 else 0

def arg (A : Fin B → X → ℝ) (x : X) : ℝ :=
  1 + 1/(B:ℝ) - (2/(B:ℝ)) * ∑ i, A i x

def wave (A : Fin B → X → ℝ) (j : ℕ) (x : X) : ℝ := T (arg A x) j

lemma approx (hb : 0 < B) (A : Fin B → X → ℝ)
    (ha : ∀ i x, A i x = 0 ∨ A i x = 1) (j : ℕ) (x : X) :
    |wave A j x - T (1+1/(B:ℝ)) j * (1-hit A x)| ≤ 1 := by
  have hB : 0 < (B:ℝ) := by exact_mod_cast hb
  unfold hit wave
  split
  next h =>
    obtain ⟨i,hi⟩ := h
    have l : 1 ≤ ∑ i, A i x := by
      rw [← hi]
      exact single_le_sum (f := fun i => A i x)
        (fun i _ => by rcases ha i x with hh|hh <;> simp [hh]) (mem_univ i)
    have u : ∑ i, A i x ≤ (B:ℝ) := by
      have e : ∑ _i : Fin B, (1:ℝ) = B := by simp
      rw [← e]
      exact sum_le_sum (fun i _ => by rcases ha i x with hh|hh <;> simp [hh])
    rw [sub_self,mul_zero,sub_zero]
    apply oscillation <;> unfold arg <;> field_simp
    · apply (lt_div_iff₀ hB).mpr; linarith
    · apply (div_lt_iff₀ hB).mpr; linarith
  next h =>
    push_neg at h
    have e : ∀ i, A i x = 0 := fun i => (ha i x).resolve_right (h i)
    simp [arg,e]

variable (L : (X → ℝ) →ₗ[ℝ] ℝ)

lemma times_arg (hb : 0 < B) (A : Fin B → X → ℝ) (g : X → ℝ) {r : ℝ}
    (hg : |L g| ≤ r) (ha : ∀ i, |L (A i * g)| ≤ r) :
    |L (arg A * g)| ≤ 4*r := by
  have hB : 1 ≤ (B:ℝ) := by exact_mod_cast hb
  have ev : arg A * g = (1+1/(B:ℝ)) • g - (2/(B:ℝ)) • ∑ i, A i * g := by
    funext x
    simp only [Pi.mul_apply,arg,Pi.sub_apply,Pi.smul_apply,smul_eq_mul,sum_apply,
      sum_mul,sub_mul,mul_assoc]
  have hs : |∑ i, L (A i * g)| ≤ B*r := by
    apply (abs_sum_le_sum_abs ..).trans
    simpa using sum_le_sum (s := univ) (fun i _ => ha i)
  rw [ev,map_sub,L.map_smul,L.map_smul,map_sum,smul_eq_mul,smul_eq_mul]
  apply (abs_sub _ _).trans
  rw [abs_mul,abs_mul,abs_of_nonneg (by positivity : 0 ≤ 1+1/(B:ℝ)),
    abs_of_nonneg (by positivity : 0 ≤ 2/(B:ℝ))]
  have hc : 1 + 1/(B:ℝ) ≤ 2 := by
    field_simp
    apply (div_le_iff₀ (by positivity : (0:ℝ) < B)).mpr
    linarith
  have a := mul_le_mul hc hg (abs_nonneg _) (by norm_num)
  have b := mul_le_mul_of_nonneg_left hs (by positivity : 0 ≤ 2/(B:ℝ))
  rw [show 2/(B:ℝ) * (B*r) = 2*r by field_simp; ring] at b
  linarith only [a,b]

theorem price (hb : 0 < B) (A : Fin B → X → ℝ) (C : (X → ℝ) → Prop)
    (close : ∀ g, C g → ∀ i, C (A i * g))
    {δ : ℝ} (bound : ∀ g, C g → |L g| ≤ δ) (j : ℕ) :
    ∀ g, C g → |L (wave A j * g)| ≤ 9^j * δ := by
  induction j using Nat.twoStepInduction with
  | zero =>
    intro g hg
    have h : wave A 0 = 1 := by funext x; rfl
    simpa only [h,one_mul,pow_zero] using bound g hg
  | one =>
    intro g hg
    have h : wave A 1 = arg A := by funext x; rfl
    rw [h,pow_one]
    have nn := (abs_nonneg _).trans (bound g hg)
    linarith only [nn,times_arg L hb A g (bound g hg) (fun i => bound _ (close g hg i))]
  | more j ih0 ih1 =>
    intro g hg
    have ev : wave A (j+2) * g =
        (2:ℝ) • (arg A * (wave A (j+1) * g)) - wave A j * g := by
      funext x
      simp only [Pi.mul_apply,Pi.sub_apply,Pi.smul_apply,smul_eq_mul,wave,T]
      ring
    have a := times_arg L hb A _ (ih1 g hg) (fun i => by
      rw [mul_left_comm]
      exact ih1 _ (close g hg i))
    rw [ev,map_sub,L.map_smul,smul_eq_mul]
    apply (abs_sub _ _).trans
    rw [abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]
    have nn := mul_nonneg (by positivity : (0:ℝ) ≤ 9^j) ((abs_nonneg _).trans (bound g hg))
    rw [pow_succ,pow_succ]
    rw [pow_succ] at a
    linarith only [a,ih0 g hg,nn]

theorem union_bound (hb : 0 < B) (A : Fin B → X → ℝ)
    (ha : ∀ i x, A i x = 0 ∨ A i x = 1)
    (C : (X → ℝ) → Prop) (unit : C 1) (close : ∀ g, C g → ∀ i, C (A i * g))
    {δ : ℝ} (bound : ∀ g, C g → |L g| ≤ δ) (zero : L 1 = 0)
    (rangeL : ∀ g, (∀ x, |g x| ≤ 1) → |L g| ≤ 2) (j : ℕ) :
    |L (hit A)| ≤ (2 + 9^j * δ) / (1 + (j:ℝ)^2 * (1/(B:ℝ))) := by
  let r : ℝ := T (1+1/(B:ℝ)) j
  have low : 1 + (j:ℝ)^2 * (1/(B:ℝ)) ≤ r := (growth (by positivity) j).1
  have a := price L hb A C close bound j 1 unit
  rw [mul_one] at a
  have b := rangeL (wave A j - r • (1 - hit A)) (approx hb A ha j)
  rw [map_sub,L.map_smul,map_sub,zero,smul_eq_mul] at b
  have e := abs_sub (L (wave A j) - r * (0 - L (hit A))) (L (wave A j))
  rw [show L (wave A j) - r * (0 - L (hit A)) - L (wave A j) = r * L (hit A) by ring,
    abs_mul,abs_of_nonneg (show 0 ≤ r by exact le_trans (by positivity) low)] at e
  apply (le_div_iff₀ (by positivity)).mpr
  rw [mul_comm]
  exact (mul_le_mul_of_nonneg_right low (abs_nonneg _)).trans (e.trans (add_le_add b a))

end AffineUnion

#print axioms AffineUnion.oscillation
#print axioms AffineUnion.growth
#print axioms AffineUnion.price
#print axioms AffineUnion.union_bound
