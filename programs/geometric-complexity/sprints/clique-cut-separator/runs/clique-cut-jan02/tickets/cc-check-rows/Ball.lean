import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace RowReview

/-- Closed intervals cover all slopes in [0,1], including the endpoint. -/
theorem interval (u q : ℝ) (hq : 0 ≤ q) (j : ℕ)
    (hj : 0 < j) (hb : q ≤ j*u) :
    ∃ i : ℕ, i < j ∧ i*u ≤ q ∧ q ≤ (i+1 : ℝ)*u := by
  induction j with
  | zero => omega
  | succ j ih =>
    rw [Nat.cast_succ] at hb
    by_cases last : j*u ≤ q
    · exact ⟨j, Nat.lt_succ_self j, last, hb⟩
    · have jp : 0 < j := by
        by_contra h
        have hj0 : j = 0 := by omega
        simp [hj0, hq] at last
      obtain ⟨i, lt, hi⟩ := ih jp (le_of_not_ge last)
      exact ⟨i, by omega, hi⟩

/-- Coefficients a and b are fixed, so this is an ordinary linear inequality. -/
noncomputable def row (a b u v w : ℝ) := a*u + b*v ≤ Real.sqrt (a^2+b^2)*w

theorem honest (a b u v w : ℝ) (hw : 0 ≤ w) (he : w^2 = u^2+v^2) :
    row a b u v w := by
  have rhs : 0 ≤ Real.sqrt (a^2+b^2)*w := by positivity
  have hs : (a*u+b*v)^2 ≤ (Real.sqrt (a^2+b^2)*w)^2 := by
    rw [mul_pow, Real.sq_sqrt (by positivity), he]
    linarith [sq_nonneg (a*v-b*u)]
  exact le_of_sq_le_sq hs rhs

/-- The inequality for the nearest slope certifies a relative squared deficit. -/
theorem nearest (a b u v w : ℝ) (ha : 0 < a) (hb : 0 ≤ b)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (he : -u ≤ a*v-b*u ∧ a*v-b*u ≤ u)
    (hr : row a b u v w) :
    0 ≤ w ∧ a^2 * (u^2+v^2-w^2) ≤ u^2+v^2 := by
  unfold row at hr
  have hp : 0 ≤ a*u+b*v := by positivity
  have hs := pow_le_pow_left₀ hp hr 2
  rw [mul_pow, Real.sq_sqrt (by positivity)] at hs
  have hh : (a*v-b*u)^2 ≤ u^2 := by
    linarith [mul_nonneg (sub_nonneg.mpr he.2) (sub_nonneg.mpr he.1)]
  have gap : (a^2+b^2)*(u^2+v^2-w^2) ≤ u^2 := by linarith
  constructor
  · exact nonneg_of_mul_nonneg_right (hp.trans hr) (by positivity)
  · rcases le_total (u^2+v^2-w^2) 0 with ng|pg
    · exact (mul_nonpos_of_nonneg_of_nonpos (sq_nonneg a) ng).trans (by positivity)
    · linarith [mul_nonneg (sq_nonneg b) pg, sq_nonneg v]

def fan (j : ℕ) (u v w : ℝ) :=
  ∀ i : ℕ, i < j → row (2*j) (2*i+1) u v w ∧ row (2*j) (2*i+1) v u w

theorem ordered (j : ℕ) (hj : 0 < j) (u v w : ℝ) (hv : 0 ≤ v) (hu : v ≤ u)
    (hf : fan j u v w) : 0 ≤ w ∧ 4*(j : ℝ)^2*(u^2+v^2-w^2) ≤ u^2+v^2 := by
  have up := hv.trans hu
  obtain ⟨i, hi, l, r⟩ := interval u (j*v) (by positivity) j hj
    (mul_le_mul_of_nonneg_left hu (by positivity))
  have h := nearest (2*j) (2*i+1) u v w (by positivity) (by positivity) up hv
    ⟨by linarith, by linarith⟩ (hf i hi).1
  exact ⟨h.1, by linarith [h.2]⟩

theorem merge (j : ℕ) (hj : 0 < j) (u v w : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (hf : fan j u v w) : 0 ≤ w ∧ 4*(j : ℝ)^2*(u^2+v^2-w^2) ≤ u^2+v^2 := by
  rcases le_total v u with h|h
  · exact ordered j hj u v w hv h hf
  · rw [add_comm (u^2)]
    exact ordered j hj v u w hu h (fun i hi => (hf i hi).symm)

noncomputable def energyList (xs : List ℝ) := (xs.map (fun x => x^2)).sum

/-- The last unpaired wire is passed as an equality. -/
inductive Layer (j : ℕ) : List ℝ → List ℝ → Prop where
  | nil : Layer j [] []
  | last (u : ℝ) : Layer j [u] [u]
  | pair {u v w : ℝ} {xs ys : List ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v)
      (hf : fan j u v w) (rest : Layer j xs ys) :
      Layer j (u :: v :: xs) (w :: ys)

theorem layer_loss (j : ℕ) (hj : 0 < j) {xs ys : List ℝ} (h : Layer j xs ys) :
    4*(j : ℝ)^2*(energyList xs - energyList ys) ≤ energyList xs ∧
    ys.length ≤ xs.length ∧ 2*ys.length ≤ xs.length+1 := by
  induction h with
  | nil => simp [energyList]
  | last u => simp [energyList, sq_nonneg]
  | @pair u v w xs ys hu hv hf _ ih =>
    have hp := (merge j hj u v w hu hv hf).2
    obtain ⟨loss, sz, odd⟩ := ih
    have add (v : ℝ) (vs : List ℝ) : energyList (v :: vs) = v^2 + energyList vs := rfl
    simp only [add, List.length_cons]
    exact ⟨by linarith, by omega, by omega⟩

/-- After j positive levels at least (2j+1)/(4j) of the squared norm remains. -/
theorem retained (E : ℕ → ℝ) (h0 : 0 ≤ E 0) (n : ℕ) (hn : 0 < n)
    (step : ∀ i < n, 4*((i : ℝ)+1)^2*(E i - E (i+1)) ≤ E i) :
    (2*(n : ℝ)+1)*E 0 ≤ 4*n*E n := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases hz : n = 0
    · subst n
      have hs := step 0 (by omega)
      norm_num at hs ⊢
      linarith
    have hp : 0 < (n : ℝ) := by exact_mod_cast (show 0 < n by omega)
    have prev := ih (by omega) (fun i hi => step i (by omega))
    have x := mul_le_mul_of_nonneg_left prev
      (show (0 : ℝ) ≤ 4*((n : ℝ)+1)^2-1 by nlinarith)
    have y := mul_le_mul_of_nonneg_left (step n (by omega)) (show 0 ≤ 4*(n : ℝ) by positivity)
    rw [Nat.cast_succ]
    apply le_of_mul_le_mul_left _ (show 0 < 4*(n : ℝ)*(n+1) by positivity)
    linarith only [x, y, mul_nonneg (show 0 ≤ 2*(n : ℝ)+3 by positivity) h0]

/-- Account for every pair's 2j rows by the number of wires still waiting. -/
theorem paid (N : ℕ → ℕ) (n : ℕ)
    (size : ∀ i < n, N (i+1) ≤ N i ∧ 2*N (i+1) ≤ N i+1) :
    (∑ i ∈ Finset.range n, 2*(i+1)*(N i - N (i+1))) + (2*n+4)*N n ≤ 4*N 0 + 2*n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    have a := ih (fun i hi => size i (by omega))
    obtain ⟨h1, h2⟩ := size n (by omega)
    have b := congrArg (fun x => 2*(n+1)*x) (Nat.sub_add_cancel h1)
    dsimp at b
    linarith only [a, b, h2]

/-- Simultaneous soundness and merge cost for any number of layers. -/
theorem tree (xs : ℕ → List ℝ) (n : ℕ) (layers : ∀ i < n, Layer (i+1) (xs i) (xs (i+1)))
    (root : (xs n).length = 1) :
    energyList (xs 0) ≤ 2*energyList (xs n) ∧
    (∑ i ∈ Finset.range n, 2*(i+1)*((xs i).length - (xs (i+1)).length)) + 4 ≤
      4*(xs 0).length := by
  have one := fun i hi => layer_loss (i+1) (by omega) (layers i hi)
  have nn : 0 ≤ energyList (xs 0) := by
    apply List.sum_nonneg
    intro x hx
    obtain ⟨y, _, rfl⟩ := List.mem_map.mp hx
    exact sq_nonneg _
  constructor
  · by_cases hz : n = 0
    · subst n; linarith
    have hp : 0 < (n : ℝ) := by exact_mod_cast (show 0 < n by omega)
    have keep := retained (fun i => energyList (xs i)) nn n (by omega)
      (fun i hi => by simpa only [Nat.cast_succ] using (one i hi).1)
    apply le_of_mul_le_mul_left _ (show 0 < 2*(n : ℝ) by positivity)
    linarith
  · have cost := paid (fun i => (xs i).length) n (fun i hi => (one i hi).2)
    simp only [root, mul_one] at cost
    omega

#print axioms honest
#print axioms merge
#print axioms layer_loss
#print axioms retained
#print axioms paid
#print axioms tree
end RowReview
