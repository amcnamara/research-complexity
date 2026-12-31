import Mathlib.Analysis.SpecialFunctions.Log.NegMulLog
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A sharp affine bound for the two unnormalized entropy deficits.
    Use primitives of logarithms to avoid integrating across a zero. -/
namespace DisjointCover.Sharp
open Real
noncomputable section

def J (a b : ℝ) : ℝ :=
  a * log a + b * log b - (a+b) * log ((a+b)/2)

def slope (x : ℝ) : ℝ := log 2 + log x - log (1+x)

private lemma expandJ (a b : ℝ) :
    J a b = a * log a + b * log b - (a+b) * log (a+b) + (a+b) * log 2 := by
  unfold J
  by_cases h : a+b = 0
  · simp only [h, zero_mul, sub_zero, add_zero]
  · rw [log_div h (by norm_num : (2:ℝ) ≠ 0)]
    ring

private def prim (a b c h l A B s : ℝ) :=
  (a*s+b)*log (a*s+b) + (a*s+c)*log (a*s+c)
  - a*((s+h)*log (s+h) + (s+l)*log (s+l))
  - 2*a*log a*s - A*log (s+h) - B*log (s+l)

private def grad (a b c h l A B s : ℝ) :=
  a*(log (a*s+b) + log (a*s+c) - log (s+h) - log (s+l) - 2*log a)
    - A/(s+h) - B/(s+l)

private lemma cont {h l : ℝ} (hh : 0 < h) (hl : 0 < l) (a b c A B : ℝ) :
    ContinuousOn (prim a b c h l A B) (Set.Icc 0 1) := by
  have aux (t : ℝ) (ht : 0 < t) :
      ContinuousOn (fun s : ℝ => log (s+t)) (Set.Icc 0 1) :=
    ContinuousOn.log (by fun_prop) (fun s hs => (add_pos_of_nonneg_of_pos hs.1 ht).ne')
  have p (x y : ℝ) : Continuous fun s : ℝ => (x*s+y) * log (x*s+y) :=
    continuous_mul_log.comp (by fun_prop : Continuous fun s : ℝ => x*s+y)
  have q (x : ℝ) : Continuous fun s : ℝ => (s+x) * log (s+x) :=
    continuous_mul_log.comp (by fun_prop : Continuous fun s : ℝ => s+x)
  unfold prim
  exact (((((p a b).add (p a c)).sub
    (continuous_const.mul ((q h).add (q l)))).sub
    (continuous_const.mul continuous_id')).continuousOn.sub
      (continuousOn_const.mul (aux h hh)) |>.sub (continuousOn_const.mul (aux l hl)))

private lemma der {a b c h l s : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hh : 0 < h) (hl : 0 < l) (hs : 0 < s) (A B : ℝ) :
    HasDerivAt (prim a b c h l A B) (grad a b c h l A B s) s := by
  have part (y : ℝ) (hy : 0 ≤ y) :
      HasDerivAt (fun v => (a*v+y) * log (a*v+y)) ((log (a*s+y)+1)*a) s := by
    rcases ha.eq_or_lt with he | he
    · rw [← he]
      simp only [zero_mul, zero_add, mul_zero]
      exact hasDerivAt_const _ _
    · have pos : 0 < a*s+y := by positivity
      have d := Real.hasDerivAt_mul_log pos.ne' |>.comp s
        (((hasDerivAt_id' s).const_mul a).add_const y)
      simpa only [mul_one, Function.comp_def] using d
  have ih := (hasDerivAt_id' s).add_const h
  have il := (hasDerivAt_id' s).add_const l
  have dh := Real.hasDerivAt_mul_log (add_pos hs hh).ne' |>.comp s ih
  have dl := Real.hasDerivAt_mul_log (add_pos hs hl).ne' |>.comp s il
  have d := (((((part b hb).add (part c hc)).sub ((dh.add dl).const_mul a)).sub
    ((hasDerivAt_id' s).const_mul (2*a*log a))).sub
    ((ih.log (add_pos hs hh).ne').const_mul A)).sub
    ((il.log (add_pos hs hl).ne').const_mul B)
  unfold prim grad
  simp only [Function.comp_def] at d
  convert d using 1
  ring

private lemma negative {a b c d h l A B s : ℝ} (ha : 0 ≤ a)
    (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) (he : a*d=b*c)
    (hh : 0 < h) (hl : 0 < l) (hs : 0 < s)
    (haff : A+B=b+c-a*(h+l)) (hprod : l*A+h*B=d-a*(h*l)) :
    grad a b c h l A B s ≤ 0 := by
  have h1 := add_pos hs hh
  have h2 := add_pos hs hl
  have key : A/(s+h)+B/(s+l) = (d+s*(b+c)-a*(h*l+s*(h+l)))/((s+h)*(s+l)) := by
    field_simp
    linarith only [congrArg (fun y : ℝ => s*y) haff, hprod]
  unfold grad
  rw [sub_sub _ (A/(s+h)) (B/(s+l)), key]
  rcases ha.eq_or_lt with e | hp
  · rw [← e, zero_mul, zero_mul, zero_sub, sub_zero]
    exact neg_nonpos.mpr (by positivity)
  have hp1 : 0 < a*s+b := by positivity
  have hp2 : 0 < a*s+c := by positivity
  let y := ((a*s+b)*(a*s+c))/((s+h)*(s+l)*(a*a))
  have ly : log y = log (a*s+b)+log (a*s+c)-log (s+h)-log (s+l)-2*log a := by
    unfold y
    rw [log_div (by positivity) (by positivity), log_mul hp1.ne' hp2.ne',
        log_mul (by positivity) (by positivity), log_mul h1.ne' h2.ne', log_mul hp.ne' hp.ne']
    ring
  have lim := mul_le_mul_of_nonneg_left
    (log_le_sub_one_of_pos (show 0 < y by unfold y; positivity)) ha
  rw [← ly, sub_nonpos]
  apply lim.trans
  apply le_of_eq
  unfold y
  field_simp
  linarith only [congrArg (fun z : ℝ => z*a*(s+h)*(s+l)) he]


private lemma comparison {a b c d h l A B : ℝ} (ha : 0 ≤ a)
    (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) (he : a*d=b*c)
    (hh : 0 < h) (hl : 0 < l)
    (haff : A+B=b+c-a*(h+l)) (hprod : l*A+h*B=d-a*(h*l)) :
    a*(J 1 h+J 1 l)+A*slope h+B*slope l ≤ J a b+J a c := by
  have hu : prim a b c h l A B 1 ≤ prim a b c h l A B 0 := by
    obtain ⟨s, hs, e⟩ := exists_hasDerivAt_eq_slope
      (prim a b c h l A B) (grad a b c h l A B) (show (0:ℝ) < 1 by norm_num)
      (cont hh hl a b c A B) (fun s hs => der ha hb hc hh hl hs.1 A B)
    rw [sub_zero, div_one] at e
    exact sub_nonpos.mp (e ▸ (negative ha hb hc hd he hh hl hs.1 haff hprod) :
      prim a b c h l A B 1 - prim a b c h l A B 0 ≤ 0)
  simp only [prim, mul_one, mul_zero, zero_add, sub_zero] at hu
  simp only [expandJ, slope, log_one, mul_zero, one_mul]
  linarith only [hu, congrArg (fun y : ℝ => y*log 2) haff]

/-- The full family of sharp supporting planes in (25). -/
theorem plane {a b c d h l : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (he : a*d=b*c) (hl : 0 < l) (hlt : l < h) :
    let γ := (slope h - slope l)/(h-l)
    let β := slope h + γ*l
    let L := J 1 h + J 1 l - β*(h+l) + γ*h*l
    L*a + β*(b+c) - γ*d ≤ J a b + J a c := by
  intro γ β L
  let B := (d-a*(h*l)-l*(b+c-a*(h+l)))/(h-l)
  let A := b+c-a*(h+l)-B
  have h₁ : A+B=b+c-a*(h+l) := sub_add_cancel _ _
  have h₂ : l*A+h*B=d-a*(h*l) := by
    have ht := sub_pos.mpr hlt
    unfold A B
    field_simp
    ring
  have h₃ : slope h = β-γ*l := by unfold β; ring
  have h₄ : slope l = β-γ*h := by
    have ht := sub_pos.mpr hlt
    unfold β γ
    field_simp
    ring
  have bound := comparison ha hb hc hd he (hl.trans hlt) hl h₁ h₂
  rw [h₃, h₄] at bound
  unfold L
  linarith only [bound, congrArg (fun y : ℝ => β*y) h₁, congrArg (fun y : ℝ => γ*y) h₂]

#print axioms plane

end
end DisjointCover.Sharp
