import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Redrawing unhit rows, incidence costs and positive correlation in proof.md. -/
namespace BatchReports
open Finset
noncomputable section

variable {Ω A B : Type*} [Fintype Ω]

def push (μ : Ω → ℝ) (K : Ω → Ω → ℝ) (y : Ω) : ℝ :=
  ∑ x, μ x * K x y

/-- The factor needed to compare a single transition to the original law. -/
def BoundedStep (μ : Ω → ℝ) (p : ℝ) (K : Ω → Ω → ℝ) : Prop :=
  (∀ x y, 0 ≤ K x y) ∧ ∀ y, p * push μ K y ≤ μ y

section Redraw
variable [DecidableEq A] [Fintype A]

/-- Keep the local pattern if it hits. Otherwise draw a fresh conditional pattern. -/
def redraw (q : A → ℝ) (hit : Finset A) (p : ℝ) (x y : A) : ℝ :=
  if x ∈ hit then (if x = y then 1 else 0)
  else if y ∈ hit then q y / p else 0

theorem local_conditional (q : A → ℝ) (hit : Finset A) (p : ℝ)
    (hp : 0 < p) (mass : ∑ x, q x = 1) (event : ∑ x ∈ hit, q x = p) (y : A) :
    p * push q (redraw q hit p) y = if y ∈ hit then q y else 0 := by
  have outside : ∑ x ∈ hitᶜ, q x = 1 - p := by
    have h := sum_add_sum_compl hit q
    rw [mass, event] at h
    linarith
  have yes : (∑ x ∈ hit, q x * redraw q hit p x y) =
      if y ∈ hit then q y else 0 := by
    calc
      _ = ∑ x ∈ hit, if x = y then q x else 0 := by
        apply sum_congr rfl
        intro x hx
        simp [redraw, hx, mul_ite]
      _ = _ := by simp
  have no : (∑ x ∈ hitᶜ, q x * redraw q hit p x y) =
      (1-p) * (if y ∈ hit then q y / p else 0) := by
    rw [← outside, sum_mul]
    apply sum_congr rfl
    intro x hx
    simp [redraw, mem_compl.mp hx]
  unfold push
  rw [← sum_add_sum_compl hit, yes, no]
  split
  · field_simp
    ring
  · ring

/-- The bijection e exposes the local coordinates and the unaffected ones.
It may be different for every step of the sweep. -/
theorem full_step [Fintype B] [DecidableEq B] (e : Ω ≃ A × B)
    (μ : Ω → ℝ) (q : A → ℝ) (s : B → ℝ) (hit : Finset A) (p : ℝ)
    (hp : 0 < p) (hq : ∀ a, 0 ≤ q a) (hs : ∀ b, 0 ≤ s b)
    (mass : ∑ a, q a = 1) (event : ∑ a ∈ hit, q a = p)
    (factor : ∀ ω, μ ω = q (e ω).1 * s (e ω).2) :
    BoundedStep μ p (fun x y =>
      if (e x).2 = (e y).2 then redraw q hit p (e x).1 (e y).1 else 0) := by
  constructor
  · intro x y
    dsimp
    unfold redraw
    split_ifs <;> first | exact le_rfl | exact zero_le_one | exact div_nonneg (hq _) hp.le
  intro y
  let f (z : A × B) := q z.1 * s z.2 *
    (if z.2 = (e y).2 then redraw q hit p z.1 (e y).1 else 0)
  have h : (∑ z, f z) = push q (redraw q hit p) (e y).1 * s (e y).2 := by
    rw [Fintype.sum_prod_type, push, sum_mul]
    apply sum_congr rfl
    intro a _
    simp [f, mul_ite, mul_right_comm]
  unfold push
  simp_rw [factor]
  change p * (∑ x, f (e x)) ≤ _
  rw [Equiv.sum_comp e f, h, ← mul_assoc, local_conditional q hit p hp mass event]
  split
  · exact le_rfl
  · rw [zero_mul]
    exact mul_nonneg (hq _) (hs _)
end Redraw

/-- Steps in the list run from right to left. -/
def sweep (μ : Ω → ℝ) (steps : List (Ω → Ω → ℝ)) : Ω → ℝ :=
  steps.foldr (fun K ν => push ν K) μ

/-- Domination through arbitrary overlapping updates. -/
theorem sweep_point (μ : Ω → ℝ) (p : ℝ) (steps : List (Ω → Ω → ℝ))
    (hp : 0 ≤ p) (valid : ∀ K ∈ steps, BoundedStep μ p K) (y : Ω) :
    p ^ steps.length * sweep μ steps y ≤ μ y := by
  induction steps generalizing y with
  | nil => simp [sweep]
  | cons K ks ih =>
    have ok := valid K (List.mem_cons_self ..)
    have rest := ih (fun L hL => valid L (List.mem_cons_of_mem _ hL))
    change p ^ (ks.length + 1) * push (sweep μ ks) K y ≤ μ y
    rw [pow_succ', mul_assoc]
    apply le_trans _ (ok.2 y)
    apply mul_le_mul_of_nonneg_left _ hp
    unfold push
    rw [mul_sum]
    apply sum_le_sum
    intro x _
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_right (rest x) (ok.1 x y)

/-- Equation (1) for every event of the full finite mark space. -/
theorem sweep_event (μ : Ω → ℝ) (p : ℝ) (steps : List (Ω → Ω → ℝ))
    (hp : 0 ≤ p) (valid : ∀ K ∈ steps, BoundedStep μ p K) (E : Finset Ω) :
    p ^ steps.length * (∑ y ∈ E, sweep μ steps y) ≤ ∑ y ∈ E, μ y := by
  rw [mul_sum]
  exact sum_le_sum fun y _ => sweep_point μ p steps hp valid y

/-- Double counting redraw costs in (2), for any one label assignment. -/
theorem incidence [DecidableEq A] (labels : Ω → Finset A) (U : Finset A) (b : ℕ)
    (load : ∀ a ∈ U, (univ.filter fun u => a ∈ labels u).card ≤ b) :
    (∑ u, (labels u ∩ U).card) ≤ U.card * b := by
  calc
    _ = ∑ u, ∑ a ∈ U, if a ∈ labels u then (1 : ℕ) else 0 := by
      apply sum_congr rfl
      intro u _
      rw [← sum_filter]
      have eq : U.filter (fun a => a ∈ labels u) = labels u ∩ U := by
        ext a
        simp [and_comm]
      simp [eq]
    _ ≤ ∑ _a ∈ U, b := by
      rw [sum_comm]
      apply sum_le_sum
      intro a ha
      rw [← sum_filter]
      simpa using load a ha
    _ = _ := by simp

section Correlation
variable [DecidableEq A]

/-- Expectation over independently including each point of a list, starting at s.
For a list of distinct points this is a product subset with bias θ. -/
def avg (θ : ℝ) (f : Finset A → ℝ) : List A → Finset A → ℝ
  | [], s => f s
  | a :: l, s => (1-θ) * avg θ f l s + θ * avg θ f l (insert a s)

theorem avg_antitone (θ : ℝ) (hθ : 0 ≤ θ) (hθ' : θ ≤ 1)
    (f : Finset A → ℝ) (hf : Antitone f) (l : List A) :
    Antitone (avg θ f l) := by
  induction l with
  | nil => exact hf
  | cons a l ih =>
    intro s t hst
    rw [avg, avg]
    exact add_le_add (mul_le_mul_of_nonneg_left (ih hst) (sub_nonneg.mpr hθ'))
      (mul_le_mul_of_nonneg_left (ih (insert_subset_insert a hst)) hθ)

/-- The biased-product version of Harris needed between the two uniform layers. -/
theorem harris (θ : ℝ) (hθ : 0 ≤ θ) (hθ' : θ ≤ 1)
    (f g : Finset A → ℝ) (hf : Antitone f) (hg : Antitone g) (l : List A) (s : Finset A) :
    avg θ f l s * avg θ g l s ≤ avg θ (fun t => f t * g t) l s := by
  induction l generalizing s with
  | nil => exact le_rfl
  | cons a l ih =>
    have hp := sub_nonneg.mpr hθ'
    have hf' := avg_antitone θ hθ hθ' f hf l (subset_insert a s)
    have hg' := avg_antitone θ hθ hθ' g hg l (subset_insert a s)
    have cov := mul_nonneg (mul_nonneg hθ hp)
      (mul_nonneg (sub_nonneg.mpr hf') (sub_nonneg.mpr hg'))
    rw [avg, avg, avg]
    linarith only [cov, mul_le_mul_of_nonneg_left (ih s) hp,
      mul_le_mul_of_nonneg_left (ih (insert a s)) hθ]

/-- Equation (3), supplied with the layer bounds on the two decreasing events. -/
theorem uncut (w d δ z a b c : ℝ) (hδ : δ < 1) (nn : 0 ≤ δ + z)
    (ha : (1-δ)*(w-d)/2 ≤ a) (hb : (1-δ)*(w-d)/2 ≤ b)
    (corr : a*b ≤ c) (small : c ≤ δ + z) :
    w ≤ d + 2 * Real.sqrt (δ+z) / (1-δ) := by
  have pos := sub_pos.mpr hδ
  have hs := Real.sqrt_nonneg (δ+z)
  rcases le_total w d with h | h
  · exact h.trans (le_add_of_nonneg_right (div_nonneg (by positivity) pos.le))
  have h0 : 0 ≤ (1-δ)*(w-d)/2 :=
    div_nonneg (mul_nonneg pos.le (sub_nonneg.mpr h)) (by norm_num)
  have h1 := (mul_le_mul ha hb h0 (h0.trans ha)).trans (corr.trans small)
  have h2 : (1-δ)*(w-d)/2 ≤ Real.sqrt (δ+z) := by
    by_contra! hl
    nlinarith [Real.sq_sqrt nn, mul_pos (sub_pos.mpr hl) (add_pos_of_pos_of_nonneg
      (hs.trans_lt hl) hs)]
  rw [← sub_le_iff_le_add', le_div_iff₀ pos]
  linarith
end Correlation

#print axioms local_conditional
#print axioms full_step
#print axioms sweep_point
#print axioms sweep_event
#print axioms incidence
#print axioms avg_antitone
#print axioms harris
#print axioms uncut
end
end BatchReports
