import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! An entropy proof for a disjointness table with a one-sided singleton gap.
All logarithms in this file are natural. Zero masses contribute zero. -/

namespace DisjointCheck
open Real
noncomputable section

private def poly (t : ℝ) := t + t^2/2 - t^3/6 + t^4/12 - t^5/20
private def err (t : ℝ) := (1+t) * log (1+t) - poly t
private def slope (t : ℝ) := log (1+t) - (t - t^2/2 + t^3/3 - t^4/4)

private lemma derr {t : ℝ} (ht : 0 < 1+t) : HasDerivAt err (slope t) t := by
  have h := hasDerivAt_id' t
  have i := h.const_add 1
  have p := ((((h.add ((h.pow 2).div_const 2)).sub ((h.pow 3).div_const 6)).add
    ((h.pow 4).div_const 12)).sub ((h.pow 5).div_const 20))
  unfold err poly slope
  convert (i.mul (i.log ht.ne')).sub p using 1
  field_simp
  ring

private lemma dslope {t : ℝ} (ht : 0 < 1+t) :
    HasDerivAt slope (t^4/(1+t)) t := by
  have h := hasDerivAt_id' t
  have p := ((h.sub ((h.pow 2).div_const 2)).add ((h.pow 3).div_const 3)).sub
    ((h.pow 4).div_const 4)
  unfold slope
  convert ((h.const_add 1).log ht.ne').sub p using 1
  field_simp
  ring

private lemma rising {x y : ℝ} (hx : 0 < 1+x) (h : x < y) :
    slope x ≤ slope y := by
  obtain ⟨t, ⟨ht, _⟩, e⟩ := exists_hasDerivAt_eq_slope slope
    (fun s => s^4/(1+s)) h
    (fun s hs => (dslope (show 0 < 1+s by linarith [hs.1])).continuousAt.continuousWithinAt)
    (fun s hs => dslope (by linarith [hs.1]))
  have p : 0 < 1+t := by linarith
  have m := div_nonneg (show 0 ≤ t^4 by positivity) p.le
  rw [e] at m
  linarith only [(le_div_iff₀ (sub_pos.mpr h)).mp m]

private lemma tangent (t : ℝ) (ht : 0 ≤ 1+t) : poly t ≤ (1+t)*log (1+t) := by
  rcases ht.eq_or_lt with e | p
  · have : t = -1 := by linarith
    rw [this]
    norm_num [poly]
  suffices h : 0 ≤ err t from sub_nonneg.mp h
  have e : err 0 = 0 := by simp [err, poly]
  have f : slope 0 = 0 := by simp [slope]
  rcases lt_trichotomy t 0 with lt | eq | gt
  · obtain ⟨x, ⟨hx, hx'⟩, d⟩ := exists_hasDerivAt_eq_slope err slope lt
      (fun u hu => (derr (show 0 < 1+u by linarith [hu.1])).continuousAt.continuousWithinAt)
      (fun u hu => derr (by linarith [hu.1]))
    have hs := (rising (by linarith : 0 < 1+x) hx').trans_eq f
    rw [d] at hs
    linarith [(div_le_iff₀ (sub_pos.mpr lt)).mp hs]
  · rw [eq, e]
  · obtain ⟨x, ⟨hx, _⟩, d⟩ := exists_hasDerivAt_eq_slope err slope gt
      (fun u hu => (derr (show 0 < 1+u by linarith [hu.1])).continuousAt.continuousWithinAt)
      (fun u hu => derr (by linarith [hu.1]))
    have hs := f.symm.trans_le (rising (by norm_num : (0:ℝ) < 1+0) hx)
    rw [d] at hs
    linarith [(le_div_iff₀ (sub_pos.mpr gt)).mp hs]

private lemma scale {p m t : ℝ} (hp : 0 ≤ p) (hm : 0 < m) (he : p = m*(1+t)) :
    m * poly t + p * log m ≤ p * log p := by
  have h : 0 ≤ 1+t := nonneg_of_mul_nonneg_right (he ▸ hp : 0 ≤ m*(1+t)) hm
  have b := mul_le_mul_of_nonneg_left (tangent t h) hm.le
  rcases h.eq_or_lt with e | lt
  · rw [← e, mul_zero] at he
    rw [he]
    rw [← e, zero_mul, mul_zero] at b
    simpa using b
  rw [he, log_mul hm.ne' lt.ne']
  linarith only [b]

def atom (p : ℝ) := -(p * log p)
def js (p q : ℝ) := atom ((p+q)/2) - (atom p + atom q)/2

theorem fourth {p q t : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (e : p-q = (p+q)*t) :
    (p+q)*(6*t^2+t^4)/24 ≤ js p q := by
  rcases (add_nonneg hp hq).eq_or_lt with z | h
  · have hz : p = 0 := by linarith
    have hz' : q = 0 := by linarith
    simp [js, atom, hz, hz']
  have hm : 0 < (p+q)/2 := half_pos h
  have a := scale hp hm (show p = (p+q)/2*(1+t) by linarith only [e])
  have b := scale hq hm (show q = (p+q)/2*(1+ -t) by linarith only [e])
  unfold js atom
  unfold poly at a b
  linarith only [a, b]

private lemma js_nonneg {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) : 0 ≤ js p q := by
  rcases (add_nonneg hp hq).eq_or_lt with z | h
  · exact le_trans (by simp) (fourth hp hq (show p-q = (p+q)*0 by linarith))
  exact le_trans (by positivity) (fourth hp hq
    (show p-q = (p+q)*((p-q)/(p+q)) by field_simp))

private lemma squares {u v : ℝ} (hu : 0 ≤ u) (hu' : u ≤ 1) (hv : 0 ≤ v) (hv' : v ≤ 1) :
    12*u*v ≤ (1+v)*(6*u^2+u^4) + (1-u)*(6*v^2+v^4) := by
  rcases le_total v u with h | h
  · linarith only [sq_nonneg (u-v), mul_nonneg (mul_nonneg hu hv) (sub_nonneg.mpr h),
      mul_nonneg (show 0 ≤ 1+v by linarith) (show 0 ≤ u^4 by positivity),
      mul_nonneg (sub_nonneg.mpr hu') (show 0 ≤ v^4 by positivity)]
  have rem := mul_nonneg (mul_nonneg (sub_nonneg.mpr hv') hu)
    (sub_nonneg.mpr (pow_le_pow_left₀ hu h 3))
  linarith only [rem, sq_nonneg (2*(u-v)+u*v), sq_nonneg (2*u^2-v^2),
    sq_nonneg (v*(u-v))]

private lemma opposite {a x y z : ℝ} (ha : 0 < a) (hx : a ≤ x) (hy : y ≤ a)
    (hy' : 0 ≤ y) (rect : x*y = a*z) :
    x+y-a-z ≤ 4 * (js a x + js a y) := by
  let u := (x-a)/(x+a)
  let v := (a-y)/(a+y)
  have hp : 0 < x+a := by linarith
  have hq : 0 < a+y := by linarith
  have hu : 0 ≤ u := div_nonneg (sub_nonneg.mpr hx) hp.le
  have hv : 0 ≤ v := div_nonneg (sub_nonneg.mpr hy) hq.le
  have hu' : u < 1 := (div_lt_iff₀ hp).mpr (by linarith)
  have hv' : v ≤ 1 := (div_le_iff₀ hq).mpr (by linarith)
  have e : a-x = (a+x)*-u := by unfold u; rw [add_comm a x]; field_simp
  have f : a-y = (a+y)*v := by unfold v; field_simp
  have j := fourth ha.le (ha.le.trans hx) e
  have k := fourth ha.le hy' f
  have p := sub_pos.mpr hu'
  have q : 0 < 1+v := by linarith
  have d := mul_pos p q
  have eq : (1-u)*(1+v)*(x+y-a-z) = 4*a*u*v := by
    unfold u v
    field_simp
    linear_combination 4*a*rect
  apply le_of_mul_le_mul_left _ d
  rw [eq]
  have m := mul_le_mul_of_nonneg_left (add_le_add j k) d.le
  have ix : (1-u)*(a+x) = 2*a := by linarith only [e]
  have iy : (1+v)*(a+y) = 2*a := by linarith only [f]
  have i := congrArg (fun t : ℝ => t*(1+v)*(6*u^2+u^4)) ix
  have l := congrArg (fun t : ℝ => t*(1-u)*(6*v^2+v^4)) iy
  have sq := mul_le_mul_of_nonneg_left (squares hu hu'.le hv hv') ha.le
  linear_combination 4*m - i/6 - l/6 + sq/3

theorem corner {a x y z : ℝ} (ha : 0 ≤ a) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hz : 0 ≤ z) (rect : x*y = a*z) :
    x+y-a-z ≤ 4 * (js a x + js a y) := by
  rcases ha.eq_or_lt with h | p
  · subst a
    linarith only [hx, hy, hz, fourth le_rfl hx (show 0-x = (0+x)*(-1) by ring),
      fourth le_rfl hy (show 0-y = (0+y)*(-1) by ring)]
  have same (h : 0 ≤ (x-a)*(y-a)) : x+y-a-z ≤ 4 * (js a x + js a y) := by
    have h' : x+y-a-z ≤ 0 := by
      apply le_of_mul_le_mul_left _ p
      linarith only [rect, h]
    linarith only [h', js_nonneg ha hx, js_nonneg ha hy]
  rcases le_total a x with ax | xa <;> rcases le_total a y with ay | ya
  · exact same (mul_nonneg (sub_nonneg.mpr ax) (sub_nonneg.mpr ay))
  · exact opposite p ax ya hy rect
  · rw [add_comm x y, add_comm (js a x)]
    exact opposite p ay xa hx ((mul_comm y x).trans rect)
  · exact same (mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr xa) (sub_nonpos.mpr ya))

#print axioms fourth
#print axioms corner

variable {ι : Type} [Fintype ι]

def entropy (p : ι → ℝ) := ∑ i, atom (p i)
def blend (p q : ι → ℝ) := fun i => (p i + q i)/2

private lemma blend_gain (p q : ι → ℝ) :
    ∑ i, js (p i) (q i) = entropy (blend p q) - (entropy p + entropy q)/2 := by
  simp only [js, entropy, blend, Finset.sum_sub_distrib, div_eq_mul_inv, ← Finset.sum_mul,
    Finset.sum_add_distrib]

theorem gain {a x y z : ι → ℝ} {δ : ℝ} (ha : ∀ i, 0 ≤ a i) (hx : ∀ i, 0 ≤ x i)
    (hy : ∀ i, 0 ≤ y i) (hz : ∀ i, 0 ≤ z i) (rect : ∀ i, x i*y i = a i*z i)
    (a1 : ∑ i, a i = 1) (x1 : ∑ i, x i = 1) (y1 : ∑ i, y i = 1)
    (z1 : ∑ i, z i ≤ 1-δ) :
    ((entropy a + entropy x)/2 + (entropy a + entropy y)/2)/2 + δ/8 ≤
      (entropy (blend a x) + entropy (blend a y))/2 := by
  have h := Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    corner (ha i) (hx i) (hy i) (hz i) (rect i)
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, a1, x1, y1,
    blend_gain] at h
  linarith only [h, z1]

theorem ent_nonneg {p : ι → ℝ} (hp : ∀ i, 0 ≤ p i) (h1 : ∑ i, p i = 1) :
    0 ≤ entropy p := by
  apply Finset.sum_nonneg
  intro i hi
  have h : p i ≤ 1 :=
    (Finset.single_le_sum (f := p) (fun j _ => hp j) hi).trans_eq h1
  exact neg_nonneg.mpr (mul_nonpos_of_nonneg_of_nonpos (hp i) (log_nonpos (hp i) h))

theorem ent_cap [Nonempty ι] {p : ι → ℝ} (hp : ∀ i, 0 ≤ p i) (h1 : ∑ i, p i = 1) :
    entropy p ≤ log (Fintype.card ι) := by
  have r : 0 < (Fintype.card ι : ℝ) := by positivity
  have bound (i : ι) :
      atom (p i) ≤ p i * log (Fintype.card ι) + (Fintype.card ι : ℝ)⁻¹ - p i := by
    rcases (hp i).eq_or_lt with z | pos
    · rw [← z]
      simp [atom]
    have h := log_le_sub_one_of_pos (div_pos (inv_pos.mpr r) pos)
    rw [log_div (inv_pos.mpr r).ne' pos.ne', log_inv] at h
    have hm := mul_le_mul_of_nonneg_right h pos.le
    rw [sub_mul, sub_mul, div_mul_cancel₀ _ pos.ne'] at hm
    unfold atom
    linarith only [hm]
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => bound i)
  simpa only [entropy, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.sum_mul,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_inv_cancel₀ r.ne', h1,
    one_mul, add_sub_cancel_right] using h

#print axioms gain
#print axioms ent_cap

abbrev Mask (k : ℕ) := Fin k → Bool

def hits {k : ℕ} (A B : Mask k) : ℕ := ∑ i, if A i && B i then 1 else 0

/-- Average over disjoint pairs by assigning a fresh fair bit to one side. -/
def roll : (k : ℕ) → (Mask k → Mask k → ℝ) → ℝ
  | 0, f => f (fun _ => false) (fun _ => false)
  | k+1, f => roll k fun A B =>
    ((f (Fin.cons false A) (Fin.cons false B) + f (Fin.cons true A) (Fin.cons false B))/2 +
     (f (Fin.cons false A) (Fin.cons false B) + f (Fin.cons false A) (Fin.cons true B))/2)/2

variable {k : ℕ}

private lemma step (A B : Mask k) (u v : Bool) :
    hits (k := k+1) (Fin.cons u A) (Fin.cons v B) = (if u && v then 1 else 0) + hits A B := by
  simp only [hits, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ]

private lemma roll_le (z x y : Mask k → Mask k → ℝ) (c : ℝ)
    (h : ∀ A B, hits A B = 0 → z A B + c ≤ (x A B + y A B)/2) :
    roll k z + c ≤ (roll k x + roll k y)/2 := by
  induction k with
  | zero => exact h _ _ (by simp [hits])
  | succ k ih =>
    rw [roll, roll, roll]
    apply ih
    intro A B d
    have a := h (Fin.cons false A) (Fin.cons false B) (by simp [step, d])
    have b := h (Fin.cons true A) (Fin.cons false B) (by simp [step, d])
    have e := h (Fin.cons false A) (Fin.cons true B) (by simp [step, d])
    linarith only [a,b,e]

private lemma roll_nonneg (z : Mask k → Mask k → ℝ) (h : ∀ A B, hits A B = 0 → 0 ≤ z A B) :
    0 ≤ roll k z := by
  induction k with
  | zero => exact h _ _ (by simp [hits])
  | succ k ih =>
    rw [roll]
    apply ih
    intro A B d
    have a := h (Fin.cons false A) (Fin.cons false B) (by simp [step, d])
    have b := h (Fin.cons true A) (Fin.cons false B) (by simp [step, d])
    have e := h (Fin.cons false A) (Fin.cons true B) (by simp [step, d])
    linarith only [a,b,e]

/-- Factor slots indexed by i. Values at intersections of size at least two
have no upper bound. -/
structure Table (ι : Type) [Fintype ι] (k : ℕ) (δ : ℝ) where
  P : Mask k → Mask k → ι → ℝ
  nn : ∀ A B i, 0 ≤ P A B i
  rect : ∀ A B C D i, P C B i * P A D i = P A B i * P C D i
  disj : ∀ A B, hits A B = 0 → ∑ i, P A B i = 1
  once : ∀ A B, hits A B = 1 → ∑ i, P A B i ≤ 1-δ

variable {δ : ℝ}
namespace Table

def left (T : Table ι (k+1) δ) : Table ι k δ where
  P A B := blend (T.P (Fin.cons false A) (Fin.cons false B))
    (T.P (Fin.cons true A) (Fin.cons false B))
  nn A B i := div_nonneg (add_nonneg (T.nn _ _ i) (T.nn _ _ i)) (by norm_num)
  rect A B C D i := by
    unfold blend
    have h (a b : Bool) := T.rect (Fin.cons a A) (Fin.cons false B)
      (Fin.cons b C) (Fin.cons false D) i
    linear_combination (h false false + h false true + h true false + h true true) / 4
  disj A B d := by
    simp only [blend, div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib]
    rw [T.disj _ _ (by simp [step, d]), T.disj _ _ (by simp [step, d])]
    norm_num
  once A B d := by
    simp only [blend, div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib]
    linarith only [T.once (Fin.cons false A) (Fin.cons false B) (by simp [step, d]),
      T.once (Fin.cons true A) (Fin.cons false B) (by simp [step, d])]

def right (T : Table ι (k+1) δ) : Table ι k δ where
  P A B := blend (T.P (Fin.cons false A) (Fin.cons false B))
    (T.P (Fin.cons false A) (Fin.cons true B))
  nn A B i := div_nonneg (add_nonneg (T.nn _ _ i) (T.nn _ _ i)) (by norm_num)
  rect A B C D i := by
    unfold blend
    have h (a b : Bool) := T.rect (Fin.cons false A) (Fin.cons a B)
      (Fin.cons false C) (Fin.cons b D) i
    linear_combination (h false false + h false true + h true false + h true true) / 4
  disj A B d := by
    simp only [blend, div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib]
    rw [T.disj _ _ (by simp [step, d]), T.disj _ _ (by simp [step, d])]
    norm_num
  once A B d := by
    simp only [blend, div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib]
    linarith only [T.once (Fin.cons false A) (Fin.cons false B) (by simp [step, d]),
      T.once (Fin.cons false A) (Fin.cons true B) (by simp [step, d])]

def average (T : Table ι k δ) := roll k (fun A B => entropy (T.P A B))

theorem increase (T : Table ι (k+1) δ) :
    T.average + δ/8 ≤ (T.left.average + T.right.average)/2 := by
  unfold average
  rw [roll]
  apply roll_le
  intro A B d
  exact gain (T.nn (Fin.cons false A) (Fin.cons false B))
    (T.nn (Fin.cons true A) (Fin.cons false B))
    (T.nn (Fin.cons false A) (Fin.cons true B))
    (T.nn (Fin.cons true A) (Fin.cons true B)) (T.rect _ _ _ _)
    (T.disj _ _ (by simp [step,d])) (T.disj _ _ (by simp [step,d]))
    (T.disj _ _ (by simp [step,d])) (T.once _ _ (by simp [step,d]))

theorem potential [Nonempty ι] (T : Table ι k δ) :
    T.average + k*δ/8 ≤ log (Fintype.card ι) := by
  induction k with
  | zero =>
    simp only [average, roll, Nat.cast_zero, zero_mul, zero_div, add_zero]
    exact ent_cap (T.nn _ _) (T.disj _ _ (by simp [hits]))
  | succ k ih =>
    rw [Nat.cast_succ]
    linarith only [ih T.left, ih T.right, T.increase]

theorem width [Nonempty ι] (T : Table ι k δ) :
    k*δ/8 ≤ log (Fintype.card ι) := by
  have h : 0 ≤ T.average := roll_nonneg _ fun A B d => ent_nonneg (T.nn A B) (T.disj A B d)
  linarith only [h, T.potential]

end Table

#print axioms Table.increase
#print axioms Table.width

/-- A grouped nonnegative factorization of the normalized support slacks.
The mask of the empty set needs no row hypothesis. -/
structure Groups (k L b : ℕ) (ρ : ℝ) where
  grp : Mask k → Fin L
  shift : Mask k → ℝ
  f : Mask k → Fin b → ℝ
  g : Fin L → Mask k → Fin b → ℝ
  fnn : ∀ A i, 0 ≤ f A i
  gnn : ∀ j B i, 0 ≤ g j B i
  low : ∀ A, 0 ≤ shift A
  high : ∀ A, shift A ≤ ρ-1
  disj : ∀ A B, A ≠ (fun _ => false) → hits A B = 0 →
    ∑ i, f A i * g (grp A) B i = 1+shift A
  once : ∀ A B, A ≠ (fun _ => false) → hits A B = 1 →
    ∑ i, f A i * g (grp A) B i = shift A

variable {L b : ℕ} {ρ : ℝ}
namespace Groups

abbrev Slot (L b : ℕ) := Option (Fin L × Fin b)

def row (S : Groups k L b ρ) (A : Mask k) : Slot L b → ℝ
  | none => if A = (fun _ => false) then 1 else 0
  | some (j,i) => if A = (fun _ => false) then 0 else
    if j = S.grp A then S.f A i / (1+S.shift A) else 0

def col (S : Groups k L b ρ) (B : Mask k) : Slot L b → ℝ
  | none => 1
  | some (j,i) => S.g j B i

private lemma total (S : Groups k L b ρ) (A B : Mask k) (ne : A ≠ (fun _ => false)) :
    ∑ i, S.row A i * S.col B i = (∑ i, S.f A i * S.g (S.grp A) B i) / (1+S.shift A) := by
  rw [Fintype.sum_option, Fintype.sum_prod_type]
  simp only [row, col, if_neg ne, zero_mul, zero_add]
  rw [Finset.sum_eq_single (S.grp A)]
  · simp only [if_true, div_eq_mul_inv, mul_right_comm (S.f A _), Finset.sum_mul]
  · intro j _ h
    simp [h]
  · simp

def combined (S : Groups k L b ρ) : Table (Slot L b) k (1/ρ) where
  P A B i := S.row A i * S.col B i
  nn A B i := by
    cases i with
    | none => simp [row, col]; split <;> norm_num
    | some p =>
      have pos : 0 ≤ 1 + S.shift A := add_nonneg zero_le_one (S.low A)
      apply mul_nonneg _ (S.gnn p.1 B p.2)
      simp only [row]
      split_ifs
      all_goals first | exact le_rfl | exact div_nonneg (S.fnn _ _) pos
  rect A B C D i := by ring
  disj A B h := by
    by_cases e : A = fun _ => false
    · rw [Fintype.sum_option, Fintype.sum_prod_type]
      simp [row, col, e]
    · rw [S.total A B e, S.disj A B e h, div_self (by linarith [S.low A])]
  once A B h := by
    have e : A ≠ (fun _ => false) := by
      intro z
      simp [hits, z] at h
    have p : 0 < 1+S.shift A := by linarith [S.low A]
    have q : 1+S.shift A ≤ ρ := by linarith [S.high A]
    rw [S.total A B e, S.once A B e h]
    have t := one_div_le_one_div_of_le p q
    have u : S.shift A / (1+S.shift A) = 1 - 1/(1+S.shift A) := by field_simp
    linarith only [t,u]

theorem log_width (S : Groups k L b ρ) :
    (k:ℝ)/(8*ρ) ≤ log ((L:ℝ)*b+1) := by
  have h := S.combined.width
  simp only [Slot, Fintype.card_option, Fintype.card_prod, Fintype.card_fin, Nat.cast_add,
    Nat.cast_mul, Nat.cast_one] at h
  convert h using 1
  ring

theorem grouped (S : Groups k L b ρ) (hr : 1 ≤ ρ) :
    (2:ℝ) ^ ((k:ℝ)/(8*ρ)) ≤ (L:ℝ)*b+1 := by
  have pos : 0 < (L:ℝ)*b+1 := by positivity
  have ht : 0 ≤ ρ := zero_le_one.trans hr
  rw [Real.rpow_def_of_pos (by norm_num : (0:ℝ) < 2), ← Real.exp_log pos]
  apply Real.exp_le_exp.mpr
  have hi : log 2 ≤ 1 := by linarith [Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)]
  exact (mul_le_of_le_one_left (by positivity) hi).trans S.log_width

end Groups

#print axioms Groups.combined
#print axioms Groups.log_width
#print axioms Groups.grouped

end
end DisjointCheck
