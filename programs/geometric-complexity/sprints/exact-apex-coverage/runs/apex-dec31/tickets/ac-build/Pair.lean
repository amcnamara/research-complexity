import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/- Strict comparisons in the prescribed pair graph. Start *after* the two
   absolute values. In particular the later monitored max is not fed back. -/
namespace ApexPrecision

def fold : ℕ → ℝ → ℝ → ℝ
  | 0, a, _ => a
  | n+1, a, b => fold n |a - 2^n * b| b

def clear : ℕ → ℝ → ℝ → Prop
  | 0, _, _ => True
  | n+1, a, b => a ≠ 2^n * b ∧ clear n |a - 2^n * b| b

def next (n : ℕ) (a b : ℝ) := min (fold n a b) (b - fold n a b)

def strictBlock (n : ℕ) (a b : ℝ) :=
  clear n a b ∧ fold n a b ≠ b - fold n a b ∧ next n a b ≠ 0

def strictRun (n : ℕ) : ℕ → ℝ → ℝ → Prop
  | 0, _, _ => True
  | j+1, a, b => strictBlock n a b ∧ strictRun n j b (next n a b)

def off (a b : ℝ) := ∀ z : ℤ, 2 * a ≠ z * b

private theorem flip (a b : ℝ) (h : off a b) (z : ℤ) :
    off |a - z * b| b := by
  intro i hi
  rcases le_total 0 (a - z * b) with ha | ha
  · rw [abs_of_nonneg ha] at hi
    apply h (2*z+i)
    push_cast
    linarith
  · rw [abs_of_nonpos ha] at hi
    apply h (2*z-i)
    push_cast
    linarith

/-- Inside the folding interval, all comparisons are strict off the
    half-integral ratios. The last value is a signed integer shear. -/
theorem inside (n : ℕ) (a b : ℝ) (ha : 0 ≤ a) (hab : a ≤ 2^n*b)
    (h : off a b) :
    strictBlock n a b ∧ 0 < next n a b ∧ 2 * next n a b ≤ b ∧
      ∃ z : ℤ, next n a b = |a - z * b| := by
  induction n generalizing a with
  | zero =>
    simp only [pow_zero, one_mul] at hab
    have h0 := h 0
    have h1 := h 1
    have h2 := h 2
    norm_num at h0 h1 h2
    have ha' : 0 < a := lt_of_le_of_ne ha (Ne.symm h0)
    have hb' : 0 < b-a := sub_pos.mpr (lt_of_le_of_ne hab h2)
    simp only [strictBlock, clear, fold, next, true_and]
    rcases le_total a (b-a) with hl | hr
    · rw [min_eq_left hl]
      refine ⟨⟨by intro e; apply h1; linarith, ne_of_gt ha'⟩, ha', by linarith, 0, ?_⟩
      simpa using (abs_of_pos ha').symm
    · rw [min_eq_right hr]
      refine ⟨⟨by intro e; apply h1; linarith, ne_of_gt hb'⟩, hb', by linarith, 1, ?_⟩
      norm_num
      rw [abs_of_nonpos (by linarith)]
      ring
  | succ n ih =>
    rw [pow_succ] at hab
    have hn : a ≠ 2^n*b := by
      have he := h (2 * 2^n)
      push_cast at he
      intro eq
      apply he
      rw [eq]
      ring
    have ho := flip a b h (2^n)
    push_cast at ho
    obtain ⟨⟨hc,hm,hz⟩,hp,hb,z,he⟩ :=
      ih _ (abs_nonneg _) (abs_le.mpr ⟨by linarith, by linarith⟩) ho
    refine ⟨⟨⟨hn,hc⟩,hm,hz⟩,hp,hb,?_⟩
    change ∃ i : ℤ, next n |a - 2^n*b| b = |a - i * b|
    rw [he]
    rcases le_total 0 (a - 2^n * b) with hl | hr
    · refine ⟨2^n + z, ?_⟩
      rw [abs_of_nonneg hl]
      push_cast
      congr 1
      ring
    · refine ⟨2^n - z, ?_⟩
      rw [abs_of_nonpos hr, ← abs_neg (-(a - 2^n*b) - z * b)]
      push_cast
      congr 1
      ring

private theorem high (n : ℕ) (a b : ℝ) (hb : 0 < b) (ha : (2^n+1)*b < a) :
    clear n a b ∧ 2*b < fold n a b := by
  induction n generalizing a with
  | zero => exact ⟨trivial, by simpa [fold, show (1:ℝ)+1 = 2 by norm_num] using ha⟩
  | succ n ih =>
    rw [pow_succ] at ha
    have h2 : 2^n*b < a := by
      have : 0 < (2:ℝ)^n*b := by positivity
      linarith
    exact ⟨⟨ne_of_gt h2, (ih _ (by rw [abs_of_pos (sub_pos.mpr h2)]; linarith)).1⟩,
      (ih _ (by rw [abs_of_pos (sub_pos.mpr h2)]; linarith)).2⟩

private theorem neg (n : ℕ) (a b : ℝ) (hb : b < 0) (ha : 0 < a) :
    clear n a b ∧ 0 < fold n a b := by
  induction n generalizing a with
  | zero => exact ⟨trivial,ha⟩
  | succ n ih =>
    have h : 2^n*b < 0 := mul_neg_of_pos_of_neg (by positivity) hb
    obtain ⟨c,f⟩ := ih |a - 2^n * b| (by rw [abs_pos]; linarith)
    exact ⟨⟨by linarith,c⟩,f⟩

theorem tail (n j : ℕ) (hn : 8 ≤ (2:ℝ)^n) (a b : ℝ) (hb : b < 0) (ha : b ≤ a) :
    strictRun n j a b := by
  induction j generalizing a b with
  | zero => trivial
  | succ j ih =>
    have aux : clear n a b ∧ 0 < fold n a b := by
      cases n with
      | zero => norm_num at hn
      | succ n =>
        rw [pow_succ] at hn
        have hp : 2^n*b < a := by nlinarith
        obtain ⟨c,f⟩ := neg n |a - 2^n*b| b hb (by rw [abs_pos]; linarith)
        exact ⟨⟨ne_of_gt hp,c⟩,f⟩
    have he : next n a b < b :=
      lt_of_le_of_lt (min_le_right _ _) (by linarith [aux.2])
    exact ⟨⟨aux.1,by linarith [aux.2],ne_of_lt (he.trans hb)⟩,
      ih b _ (he.trans hb) he.le⟩

theorem outside (n j : ℕ) (hn : 8 ≤ (2:ℝ)^n) (a b : ℝ) (hb : 0 < b)
    (ha : (2^n+1)*b < a) : strictRun n j a b := by
  cases j with
  | zero => trivial
  | succ j =>
    obtain ⟨hc,hf⟩ := high n a b hb ha
    have he : next n a b < 0 := lt_of_le_of_lt (min_le_right _ _) (by linarith)
    exact ⟨⟨hc,by linarith,ne_of_lt he⟩,tail n j hn b _ he (he.trans hb).le⟩


/-- Keeping an integer pair under the very same shear gives a new
    integer second coordinate at most half as large. -/
theorem contract (n : ℕ) (hn : 8 ≤ (2:ℝ)^n) (a b : ℝ) (A B : ℤ)
    (hA : 1 ≤ A) (hB : 1 ≤ B) (hA' : A ≤ 7) (hB' : B ≤ 7)
    (E : ℝ) (hE : E ≤ 1/64)
    (ha : |a - A| ≤ E) (hb : |b - B| ≤ E)
    (det : a * B ≠ b * A) :
    strictBlock n a b ∧ 0 < next n a b ∧ 1/2 < b ∧
      ∃ C : ℤ, 0 ≤ C ∧ 2*C ≤ B ∧ |next n a b - C| ≤ 10*E ∧
        b * C ≠ next n a b * B := by
  have hAr : (1:ℝ) ≤ A := by exact_mod_cast hA
  have hBr : (1:ℝ) ≤ B := by exact_mod_cast hB
  have hAr' : (A:ℝ) ≤ 7 := by exact_mod_cast hA'
  have hBr' : (B:ℝ) ≤ 7 := by exact_mod_cast hB'
  have he : 0 ≤ E := (abs_nonneg _).trans ha
  have ha2 := abs_le.mp ha
  have hb2 := abs_le.mp hb
  have ap : 0 < a := by linarith
  have bp : 1/2 < b := by linarith
  have ba : a ≤ (29/4)*b := by linarith
  have ho : off a b := by
    intro z hz
    have zp : (0:ℝ) ≤ z := by nlinarith
    have zq : (z:ℝ) ≤ 16 := by nlinarith
    have near : |((z*B-2*A : ℤ):ℝ)| < 1 := by
      push_cast
      have aux : |(z:ℝ)*(b-B)| ≤ 16*E := by
        rw [abs_mul, abs_of_nonneg zp]
        exact mul_le_mul zq hb (abs_nonneg _) (by norm_num)
      rw [abs_lt]
      constructor <;> linarith [(abs_le.mp aux).1,(abs_le.mp aux).2]
    have neari : |z*B-2*A| < 1 := by exact_mod_cast near
    rw [abs_lt] at neari
    have zi : z*B = 2*A := by omega
    have zr : (z:ℝ)*B = 2*A := by exact_mod_cast zi
    apply det
    linarith only [congrArg (fun u : ℝ => u * B) hz, congrArg (fun u : ℝ => u * b) zr]
  obtain ⟨ok,p,q,z,r⟩ := inside n a b ap.le (by nlinarith) ho
  refine ⟨ok,p,bp,|A-z*B|,abs_nonneg _,?_⟩
  have sz : |(z:ℝ)| ≤ 8 := by
    rw [r] at q
    have val := abs_le.mp (show |a-z*b| ≤ b/2 by linarith)
    rw [abs_le]
    constructor <;> nlinarith
  have approx : |next n a b - (↑(|A-z*B|) : ℝ)| ≤ 10*E := by
    rw [r]
    push_cast
    refine (abs_abs_sub_abs_le _ _).trans ?_
    have aux : |(z:ℝ)*(b-B)| ≤ 8*E := by
      rw [abs_mul]
      exact mul_le_mul sz hb (abs_nonneg _) (by norm_num)
    rw [abs_le]
    constructor <;> linarith [(abs_le.mp aux).1,(abs_le.mp aux).2]
  have sm : 2 * |(A:ℝ)-z*B| < B + 1 := by
    push_cast at approx
    linarith [(abs_le.mp approx).1]
  have smi : 2 * |A-z*B| < B + 1 := by exact_mod_cast sm
  refine ⟨by omega, approx, ?_⟩
  intro eq
  rw [r] at eq
  push_cast at eq
  have signs : (a-z*b) * ((A:ℝ)-z*B) ≥ 0 := by
    by_cases eq0 : A-z*B = 0
    · have eqr : (A:ℝ)-z*B = 0 := by exact_mod_cast eq0
      rw [eqr,mul_zero]
    have dif : |(a-z*b) - ((A:ℝ)-z*B)| ≤ 10*E := by
      have aux : |(z:ℝ)*(b-B)| ≤ 8*E := by
        rw [abs_mul]
        exact mul_le_mul sz hb (abs_nonneg _) (by norm_num)
      rw [abs_le]
      constructor <;> linarith [(abs_le.mp aux).1,(abs_le.mp aux).2]
    rcases lt_or_gt_of_ne eq0 with l | l
    · have negi : A-z*B ≤ -1 := by omega
      have negr : (A:ℝ)-z*B ≤ -1 := by exact_mod_cast negi
      exact mul_nonneg_of_nonpos_of_nonpos (by linarith [(abs_le.mp dif).2]) (by linarith)
    · have posi : 1 ≤ A-z*B := by omega
      have posr : (1:ℝ) ≤ A-z*B := by exact_mod_cast posi
      exact mul_nonneg (by linarith [(abs_le.mp dif).1]) (by linarith)
  apply det
  rcases le_total 0 (a-z*b) with pos | neg
  · have pp : 0 < a-z*b := by rw [r] at p; rw [abs_of_nonneg pos] at p; exact p
    rw [abs_of_nonneg pos,abs_of_nonneg (show 0 ≤ (A:ℝ)-z*B by nlinarith)] at eq
    linarith
  · have nn : a-z*b < 0 := by rw [r] at p; rw [abs_of_nonpos neg] at p; linarith
    rw [abs_of_nonpos neg,abs_of_nonpos (show (A:ℝ)-z*B ≤ 0 by nlinarith)] at eq
    linarith


private theorem follow (n : ℕ) (hn : 8 ≤ (2:ℝ)^n) (l j : ℕ)
    (a b : ℝ) (A B : ℤ) (hA : 1 ≤ A) (hA' : A ≤ 7)
    (hB : 1 ≤ B) (hB' : B < 2^l) (hB7 : B ≤ 7)
    (E : ℝ) (cap : (2^n+1)*10^l*E ≤ 1/8)
    (ha : |a - A| ≤ E) (hb : |b - B| ≤ E)
    (det : a * B ≠ b * A) : strictRun n j a b := by
  induction l generalizing j a b A B E with
  | zero => norm_num at hB'; omega
  | succ l ih =>
    cases j with
    | zero => trivial
    | succ j =>
      have ep : 0 ≤ E := (abs_nonneg _).trans ha
      have pow : (1:ℝ) ≤ 10^l := one_le_pow₀ (by norm_num)
      rw [pow_succ] at cap hB'
      have ge : (8:ℝ) ≤ (2^n+1)*10^l := by nlinarith
      have bound : E ≤ 1/64 := by nlinarith
      obtain ⟨ok,p,h,C,hC,r,s,d⟩ := contract n hn a b A B hA hB hA' hB7 E bound ha hb det
      refine ⟨ok,?_⟩
      by_cases zero : C = 0
      · subst C
        simp only [Int.cast_zero, sub_zero, abs_of_pos p] at s
        have cap' : (2^n+1)*(10*E) ≤ 1/8 := by
          have w := mul_le_mul_of_nonneg_left pow
            (show 0 ≤ ((2:ℝ)^n+1)*(10*E) by positivity)
          linarith
        exact outside n j hn b _ p (by nlinarith)
      · exact ih j b _ B C hB hB7 (by omega) (by omega) (by omega) (10*E)
          (by linarith) (by linarith) s d

/-- The entire graph on this pair is strict, for either order and
    arbitrarily many blocks, within this distance of an integral pair
    and away from its exact ratio. -/
theorem near_pair (n j : ℕ) (hn : 8 ≤ (2:ℝ)^n)
    (a b : ℝ) (A B : ℤ) (hA : 1 ≤ A) (hA' : A ≤ 7)
    (hB : 1 ≤ B) (hB' : B ≤ 7) (E : ℝ)
    (small : 65536 * 2^n * E ≤ 1)
    (ha : |a - A| ≤ E) (hb : |b - B| ≤ E)
    (det : a * B ≠ b * A) : strictRun n j a b := by
  refine follow n hn 3 j a b A B hA hA' hB (by norm_num; omega) hB' E ?_ ha hb det
  have ep := (abs_nonneg _).trans ha
  nlinarith

#print axioms inside
#print axioms tail
#print axioms outside
#print axioms contract
#print axioms near_pair

end ApexPrecision
