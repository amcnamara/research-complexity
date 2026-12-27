import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Bayes updates for a finite adaptive tree with repeated queries and
arbitrary stopping. A branch has likelihood a on true and b on false.
The other branch has the likelihoods interchanged. -/

noncomputable section
namespace ReadTree
open Finset Real

def Strict (p : ℝ) : Prop := 0 < p ∧ p < 1
def prob (p a b : ℝ) := p * a + (1-p) * b
def post (p a b : ℝ) := p * a / prob p a b
def charge (p : ℝ) := (2*p-1) * log (p/(1-p))

variable {p a b : ℝ}

private theorem positive (hp : Strict p) (ha : 0 < a) (hb : 0 < b) :
    0 < prob p a b :=
  add_pos (mul_pos hp.1 ha) (mul_pos (sub_pos.mpr hp.2) hb)

private theorem complement (hp : Strict p) (ha : 0 < a) (hb : 0 < b) :
    1 - post p a b = (1-p)*b / prob p a b := by
  have h := positive hp ha hb
  rw [post, sub_div' h.ne']
  unfold prob
  ring

private theorem inside (hp : Strict p) (ha : 0 < a) (hb : 0 < b) :
    Strict (post p a b) := by
  refine ⟨div_pos (mul_pos hp.1 ha) (positive hp ha hb), sub_pos.mp ?_⟩
  rw [complement hp ha hb]
  exact div_pos (mul_pos (sub_pos.mpr hp.2) hb) (positive hp ha hb)

private theorem one_branch (hp : Strict p) (ha : 0 < a) (hb : 0 < b) :
    prob p a b * charge (post p a b) =
      (p*a - (1-p)*b) * (log (p/(1-p)) + log (a/b)) := by
  have t := positive hp ha hb
  have q : 0 < 1-p := sub_pos.mpr hp.2
  have ratio : post p a b / (1-post p a b) = p/(1-p) * (a/b) := by
    rw [complement hp ha hb, post]
    field_simp
  have scale : prob p a b * (2*post p a b - 1) = p*a - (1-p)*b := by
    rw [post, mul_sub, mul_left_comm, mul_div_cancel₀ _ t.ne', mul_one]
    unfold prob
    ring
  rw [charge, ← mul_assoc, scale, ratio,
    log_mul (div_pos hp.1 q).ne' (div_pos ha hb).ne']

/-- The increment in expected signed log odds is independent of the prior. -/
theorem gain (hp : Strict p) (ha : 0 < a) (hb : 0 < b) (h : a+b = 1) :
    prob p a b * charge (post p a b) + prob p b a * charge (post p b a)
      = charge p + (a-b)*log (a/b) := by
  have rev : log (b/a) = -log (a/b) := by rw [← log_inv, inv_div]
  rw [one_branch hp ha hb, one_branch hp hb ha, rev, charge]
  rw [show b = 1 - a by linarith]
  ring

/-- The same cost using the minority probability, as in Clip.lean. -/
theorem minority (hp : Strict p) :
    charge p = (1-2*min p (1-p)) * log ((1-min p (1-p)) / min p (1-p)) := by
  unfold charge
  have q := sub_pos.mpr hp.2
  rcases le_total p (1-p) with h|h
  · rw [min_eq_left h, log_div hp.1.ne' q.ne', log_div q.ne' hp.1.ne']
    ring
  · rw [min_eq_right h, sub_sub_cancel]
    ring


variable {I : Type} [DecidableEq I]

def update (v : I → ℝ) (i : I) (a b : ℝ) : I → ℝ :=
  Function.update v i (post (v i) a b)

private theorem update_inside {v : I → ℝ} (hv : ∀ i, Strict (v i)) (i : I)
    (ha : 0 < a) (hb : 0 < b) : ∀ j, Strict (update v i a b j) := by
  intro j
  by_cases e : j = i
  · subst j
    simpa [update] using inside (hv i) ha hb
  · simpa [update, Function.update_of_ne e] using hv j

inductive Tree (I : Type) where
  | stop
  | ask (i : I) (yes no : Tree I)

/-- Accumulate a rate per read of j and a final payoff on its posterior. -/
def value (a b : ℝ) (j : I) (pay : ℝ → ℝ) (rate : ℝ) : Tree I → (I → ℝ) → ℝ
  | .stop, v => pay (v j)
  | .ask i y n, v =>
    (if i = j then rate else 0)
    + prob (v i) a b * value a b j pay rate y (update v i a b)
    + prob (v i) b a * value a b j pay rate n (update v i b a)

/-- Expected final charge is the initial charge plus a constant per
expected read. The two children can query different sites or stop. -/
theorem stopped (ha : 0 < a) (hb : 0 < b) (h : a+b = 1) (j : I)
    (tree : Tree I) (v : I → ℝ) (hv : ∀ i, Strict (v i)) :
    value a b j charge 0 tree v =
      charge (v j) + (a-b)*log (a/b) * value a b j (fun _ => 0) 1 tree v := by
  induction tree generalizing v with
  | stop => simp [value]
  | ask i y n iy ineg =>
    rw [value, value, iy _ (update_inside hv i ha hb), ineg _ (update_inside hv i hb ha)]
    by_cases e : j = i
    · subst j
      simp only [ite_true, update, Function.update_self]
      linarith only [gain (hv i) ha hb h]
    · have mass : prob (v i) a b + prob (v i) b a = 1 := by
        unfold prob
        rw [show b = 1-a by linarith]
        ring
      simp only [if_neg (Ne.symm e), update, Function.update_of_ne e]
      linarith only [congrArg (fun t => t * charge (v j)) mass]

def atom (p : ℝ) (u : Bool) := if u then p else 1-p
def spin (u : Bool) : ℝ := if u then 1 else -1

variable [Fintype I]

def law (v : I → ℝ) (x : I → Bool) := ∏ i, atom (v i) (x i)

/-- Factor the joint mass of a word and a reply into the probability
of that reply times the new product law. Swap a and b for the other reply. -/
theorem branch (v : I → ℝ) (x : I → Bool) (i : I)
    (hp : Strict (v i)) (ha : 0 < a) (hb : 0 < b) :
    law v x * (if x i then a else b) =
      prob (v i) a b * law (update v i a b) x := by
  have rest : (∏ j ∈ univ.erase i, atom (update v i a b j) (x j)) =
      ∏ j ∈ univ.erase i, atom (v j) (x j) := by
    refine prod_congr rfl fun j hj => ?_
    rw [update, Function.update_of_ne (mem_erase.mp hj).1]
  have site : atom (v i) (x i) * (if x i then a else b) =
      prob (v i) a b * atom (update v i a b i) (x i) := by
    have hn := (positive hp ha hb).ne'
    cases ht : x i
    · simp [atom, update, complement hp ha hb, mul_div_cancel₀ _ hn]
    · simp [atom, update, post, mul_div_cancel₀ _ hn]
  unfold law
  rw [← mul_prod_erase _ (fun j => atom (v j) (x j)) (mem_univ i),
    ← mul_prod_erase _ (fun j => atom (update v i a b j) (x j)) (mem_univ i),
    rest, mul_right_comm, site, mul_assoc]

/-- Signed parity expectation. The sign convention contributes a fixed
factor depending only on the size of the set. -/
theorem parity (v : I → ℝ) (s : Finset I) :
    (∑ x : I → Bool, law v x * ∏ i ∈ s, spin (x i)) = ∏ i ∈ s, (2*v i - 1) := by
  have site (i : I) :
      (if i ∈ s then 2*v i - 1 else 1) =
        ∑ t : Bool, atom (v i) t * (if i ∈ s then spin t else 1) := by
    rw [Fintype.sum_bool]
    by_cases h : i ∈ s <;> simp [h, atom, spin]
    ring
  have total : (∏ i ∈ s, (2*v i - 1)) =
      ∏ i, (if i ∈ s then 2*v i - 1 else 1) := by
    rw [← prod_filter]
    simp
  rw [total, prod_congr rfl (fun i _ => site i), Fintype.prod_sum]
  refine sum_congr rfl fun x _ => ?_
  rw [prod_mul_distrib, ← prod_filter]
  simp [law]

theorem normalized (v : I → ℝ) : (∑ x : I → Bool, law v x) = 1 := by
  simpa using parity v ∅

end ReadTree

#print axioms ReadTree.stopped
#print axioms ReadTree.minority
#print axioms ReadTree.branch
#print axioms ReadTree.parity
#print axioms ReadTree.normalized
