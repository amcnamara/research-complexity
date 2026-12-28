import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

noncomputable section
namespace UnitError

variable {Ω : Type*} [Fintype Ω]

structure Law (Ω : Type*) [Fintype Ω] where
  wt : Ω → ℝ
  pos : ∀ r, 0 ≤ wt r
  mass : ∑ r, wt r = 1

variable (p : Law Ω)

def avg (f : Ω → ℝ) : ℝ := ∑ r, p.wt r * f r

lemma mono {f g : Ω → ℝ} (h : ∀ r, f r ≤ g r) : avg p f ≤ avg p g :=
  Finset.sum_le_sum fun r _ => mul_le_mul_of_nonneg_left (h r) (p.pos r)

lemma const (a : ℝ) : avg p (fun _ => a) = a := by
  rw [avg, ← Finset.sum_mul, p.mass, one_mul]

lemma scale (a : ℝ) (f : Ω → ℝ) :
    avg p (fun r => a * f r) = a * avg p f := by
  simp only [avg, Finset.mul_sum]
  exact Finset.sum_congr rfl fun _ _ => mul_left_comm ..

lemma plus (f g : Ω → ℝ) :
    avg p (fun r => f r + g r) = avg p f + avg p g := by
  simp [avg, mul_add, Finset.sum_add_distrib]

lemma minus (f g : Ω → ℝ) :
    avg p (fun r => f r - g r) = avg p f - avg p g := by
  simp [avg, mul_sub, Finset.sum_sub_distrib]


/- A supporting line valid even when the decoder is constant on a question. -/
def slope : ℝ := 2 - Real.sqrt 2
def density : ℝ := slope / 2
def E : ℝ := (3 + Real.sqrt 2) / 14
def mix : ℝ := 1 - Real.sqrt 2 * E

lemma root : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
lemma limits : 1 < Real.sqrt 2 ∧ Real.sqrt 2 < 3/2 := by
  have h := Real.sqrt_nonneg 2
  constructor <;> nlinarith [root]

lemma intercept : density^2 = slope - 1/2 := by
  unfold density slope
  nlinarith [root]

theorem boundary : (1 + slope) * E = 1/2 ∧ 0 < E ∧ E < 1/3 := by
  unfold E slope
  obtain ⟨lo, hi⟩ := limits
  constructor
  · nlinarith [root]
  · constructor <;> linarith

theorem rates : 0 < density ∧ density < 1 ∧ 0 < mix ∧ mix < 1 ∧
    (1-mix)*(1-density) = E ∧ mix/2 + (1-mix)*density^2 = E := by
  obtain ⟨lo, hi⟩ := limits
  have eq : mix = 1 - (3 * Real.sqrt 2 + 2)/14 := by
    unfold mix E
    nlinarith [root]
  rw [eq, intercept]
  unfold density slope E
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> nlinarith [root]

theorem dyadic :
    (1 - 37/64 : ℝ)*(1-1/4) = 81/256 ∧
    (37/64 : ℝ)/2 + (1-37/64)*(1/4)^2 = 323/1024 ∧
    (323/1024 : ℝ) ≤ 81/256 ∧ (81/256 : ℝ) < 1/3 := by norm_num

lemma support (s t a b : ℝ) (split : s + t = 1) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (sa : a ≤ s) (tb : b ≤ t) :
    (slope-s)*a + (slope-t)*b ≤ density^2 := by
  have he : slope = 2*density := by unfold density; ring
  rcases le_total s slope with hs | hs
  · have upper := mul_le_mul_of_nonneg_left sa (sub_nonneg.mpr hs)
    rcases le_total t slope with ht | ht
    · have lower := mul_le_mul_of_nonneg_left tb (sub_nonneg.mpr ht)
      rw [intercept]
      have diff := sq_nonneg (s-t)
      have square := congrArg (fun x : ℝ => x^2) split
      have sc := congrArg (fun x : ℝ => slope*x) split
      dsimp at sc square
      nlinarith only [upper, lower, diff, sc, square]
    · have low := mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr ht) hb
      rw [he] at upper low ⊢
      nlinarith only [upper, low, sq_nonneg (s-density)]
  · have up := mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hs) ha
    rcases le_total t slope with ht | ht
    · have low := mul_le_mul_of_nonneg_left tb (sub_nonneg.mpr ht)
      rw [he] at up low ⊢
      nlinarith only [up, low, sq_nonneg (t-density)]
    · have low := mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr ht) hb
      linarith [sq_nonneg density]

def val (b : Bool) : ℝ := if b then 1 else 0

lemma ave_bit (f : Ω → Bool) : 0 ≤ avg p (fun i => val (f i)) := by
  refine (const p 0).symm.le.trans (mono p ?_)
  intro i
  simp [val]
  split <;> norm_num

variable {I : Type*} [Fintype I]

lemma swap (q : Law I) (f : Ω → I → ℝ) :
    avg p (fun i => avg q (f i)) = avg q (fun j => avg p (fun i => f i j)) := by
  unfold avg
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun _ _ =>
    Finset.sum_congr rfl fun _ _ => mul_left_comm ..

lemma two (c : Ω → Bool) (f : Bool → ℝ) :
    avg p (fun i => f (c i)) =
    f false * avg p (fun i => val (!(c i))) + f true * avg p (fun i => val (c i)) := by
  rw [← scale, ← scale, ← plus]
  congr 1
  funext i
  cases h : c i <;> simp [val]

/-- No consistency condition on the two decoder outputs. -/
theorem tape (c : Ω → Bool) (d : Bool → Ω → Bool) :
    slope * avg p (fun j => val (d (c j) j)) -
    avg p (fun j => avg p (fun i => val (d (c i) j))) ≤ density^2 := by
  let s := avg p (fun i => val (!(c i)))
  let t := avg p (fun i => val (c i))
  let a := avg p (fun i => val (!c i && d false i))
  let b := avg p (fun i => val (c i && d true i))
  have parts : s + t = 1 := by
    unfold s t
    rw [← plus]
    convert const p 1 using 2
    funext i
    cases h : c i <;> simp [val]
  have sa : a ≤ s := by
    apply mono
    intro i
    cases x : c i <;> cases y : d false i <;> simp [val]
  have tb : b ≤ t := by
    apply mono
    intro i
    cases x : c i <;> cases y : d true i <;> simp [val]
  refine le_trans ?_ (support s t a b parts (ave_bit p _) (ave_bit p _) sa tb)
  unfold a b
  rw [← scale, ← minus, ← scale, ← scale, ← plus]
  apply mono
  intro j
  rw [two p c (fun m => val (d m j))]
  have sn : 0 ≤ s := ave_bit p _
  have tn : 0 ≤ t := ave_bit p _
  change slope * val (d (c j) j) - (val (d false j) * s + val (d true j) * t) ≤ _
  cases x : c j <;> cases y : d false j <;> cases z : d true j <;>
    simp only [val, x, y, z, Bool.not_true, Bool.not_false, Bool.false_and,
      Bool.true_and, if_true, Bool.false_eq_true, if_false] <;> linarith

#print axioms boundary
#print axioms rates
#print axioms dyadic
#print axioms support
#print axioms tape

variable {c : Ω → I → Bool} {d : Ω → Bool → I → Bool}

def answer (c : Ω → I → Bool) (d : Ω → Bool → I → Bool) (r : Ω) (i j : I) : ℝ :=
  val (d r (c r i) j)

lemma lowDiag (q : Law I) (e : ℝ)
    (diag : ∀ i, 1-e ≤ avg p (fun r => answer c d r i i)) :
    1-e ≤ avg p (fun r => avg q (fun i => answer c d r i i)) := by
  rw [swap p q (fun r i => answer c d r i i)]
  exact (const q (1-e)).symm.le.trans (mono q diag)

lemma highAll (q : Law I) (e δ : ℝ) (ne : 0 ≤ e) (thin : ∀ i, q.wt i ≤ δ)
    (off : ∀ i j, i ≠ j → avg p (fun r => answer c d r i j) ≤ e) :
    avg p (fun r => avg q (fun j => avg q (fun i => answer c d r i j))) ≤ e + δ := by
  rw [swap p q (fun r j => avg q (fun i => answer c d r i j))]
  refine le_trans (mono q (g := fun _ => e + δ) ?_) (const q _).le
  intro j
  rw [swap p q (fun r i => answer c d r i j)]
  classical
  refine le_trans (mono q (g := fun i => e + if i = j then 1 else 0) ?_) ?_
  · intro i
    by_cases h : i = j
    · simp only [if_pos h]
      refine le_trans (mono p (g := fun _ => 1) ?_) ?_
      · intro r
        unfold answer val
        split <;> norm_num
      · rw [const]
        linarith
    · simpa [h] using off i j h
  · rw [plus, const]
    have eq : avg q (fun i => if i = j then 1 else 0) = q.wt j := by
      simp [avg, mul_ite]
    rw [eq]
    exact add_le_add_left (thin j) _

/-- With a uniform law on N symbols, δ is 1/N. -/
theorem equality (q : Law I) (e δ : ℝ) (ne : 0 ≤ e) (thin : ∀ i, q.wt i ≤ δ)
    (diag : ∀ i, 1-e ≤ avg p (fun r => answer c d r i i))
    (off : ∀ i j, i ≠ j → avg p (fun r => answer c d r i j) ≤ e) :
    1/2 ≤ (1+slope)*e + δ := by
  have hs : 0 ≤ slope := by unfold slope; linarith [limits.2]
  have lo := mul_le_mul_of_nonneg_left (lowDiag p q e diag) hs
  have hi := highAll p q e δ ne thin off
  have h := mono p (fun r => tape q (c r) (d r))
  rw [minus, scale, const, intercept] at h
  unfold answer at lo hi
  linarith

#print axioms equality

theorem finiteImprovement (x : ℝ) (pos : 0 < x) (small : x ≤ 1) :
    let r := mix + x/8
    0 < r ∧ r < 1 ∧
    (1-r)*(1-density) ≤ E-x/16 ∧
    r*((1:ℝ)/2-x/2) + (1-r)*density^2 ≤ E-3*x/16 := by
  dsimp
  have hm : 1/2 < mix ∧ mix < 3/4 := by
    unfold mix E
    obtain ⟨lo, hi⟩ := limits
    constructor <;> nlinarith [root]
  have hd : density < 1/2 := by unfold density slope; linarith [limits.1]
  obtain ⟨_, _, _, _, yes, no⟩ := rates
  refine ⟨by linarith [hm.1], by linarith [hm.2], ?_, ?_⟩
  · nlinarith [mul_pos pos (sub_pos.mpr hd)]
  · nlinarith only [no, mul_pos pos (sub_pos.mpr hm.1), sq_nonneg x,
      mul_nonneg pos.le (sq_nonneg density)]

#print axioms finiteImprovement

end UnitError
