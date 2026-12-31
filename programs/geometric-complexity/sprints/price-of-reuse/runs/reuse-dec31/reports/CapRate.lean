import Certificate
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Algebra.Order.Floor.Semiring
import Mathlib.Tactic.Positivity

/-! Audit of the width substitution in the hour-three decision.
Certificate, Caps and Averaging are the unchanged CHECK-04 modules.
The graph, component identities, separation and price witnesses come
from the geometric argument. This file verifies what the count buys. -/
open Finset Filter
open scoped Topology
namespace CapRate

/-- The count is taken on the physical indices, not on generators or words.
P indexes distinct sources in the positive lift A. R indexes the negative
inequalities. Only the selected pairs contribute to the degree inequality. -/
theorem physical {P R A : Type*} [Fintype P] [Fintype R] [Fintype A]
    [DecidableEq R] {E M : P → Finset R} {L B : ℕ}
    (src : P → A) (inj : Function.Injective src)
    (fits : QuotaCheck.Fits E M L B)
    (enough : Fintype.card P * L ≤ 2 * QuotaCheck.number M) :
    Fintype.card P * (2*B + L) ≤ 2*B * (Fintype.card A + Fintype.card R) := by
  have rows := Fintype.card_le_of_injective src inj
  have cols : QuotaCheck.number M ≤ Fintype.card R * B := by
    rw [← QuotaCheck.double_count]
    have h := sum_le_sum (s := (univ : Finset R)) (fun l _ => fits.2 l)
    simpa only [sum_const, card_univ, smul_eq_mul] using h
  calc
    _ = 2*B*Fintype.card P + Fintype.card P*L := by ring
    _ ≤ 2*B*Fintype.card A + 2*(Fintype.card R*B) :=
      Nat.add_le_add (Nat.mul_le_mul_left _ rows)
        (enough.trans (Nat.mul_le_mul_left _ cols))
    _ = _ := by ring

noncomputable def cap (C : ℝ) : ℕ := max 1 ⌈131072 * C⌉₊

theorem roundCap {C : ℝ} (h : 0 ≤ C) :
    0 < cap C ∧ 131072 * C ≤ (cap C : ℝ) ∧ (cap C : ℝ) ≤ 131072 * (1+C) := by
  have pos : (0:ℕ) < cap C := lt_of_lt_of_le Nat.zero_lt_one (le_max_left _ _)
  refine ⟨pos, ?_, ?_⟩
  · exact (Nat.le_ceil _).trans (Nat.cast_le.mpr (le_max_right _ _))
  · unfold cap
    rw [Nat.cast_max, Nat.cast_one]
    have hlt := Nat.ceil_lt_add_one (show 0 ≤ 131072*C by positivity)
    exact max_le (by linarith) (by linarith)

/-- Uniform down to quota one. -/
theorem floorBound (x y : ℕ) (hy : 0 < y) (fits : y ≤ x) :
    x ≤ 2*y*(x/y) := by
  have lt : x < (x/y+1)*y := (Nat.div_lt_iff_lt_mul hy).mp (Nat.lt_succ_self _)
  have pos : 0 < x/y := Nat.div_pos fits hy
  calc
    _ ≤ (x/y+1)*y := lt.le
    _ ≤ (2*(x/y))*y := Nat.mul_le_mul_right _ (by omega)
    _ = _ := by ring

/-- Charge the full replaced width against the original width S.
K is allowed to vary with the instance. -/
theorem charge {I k s W : ℕ} {C K S : ℝ}
    (hs : 0 < s) (rangeS : 4*s ≤ k) (hc : 0 ≤ C)
    (fits : I * (2*cap C + k/(4*s)) ≤ 2*cap C * W)
    (cost : (W : ℝ) ≤ K * S) :
    (I : ℝ) * (2 * cap C + ((k/(4*s) : ℕ) : ℝ)) ≤ 2 * cap C * (K*S) ∧
    (I : ℝ)*k ≤ 2097152 * K * s * (1+C) * S := by
  have first : (I : ℝ) * (2 * cap C + ((k/(4*s) : ℕ) : ℝ)) ≤
      2 * cap C * (W : ℝ) := by exact_mod_cast fits
  refine ⟨first.trans (mul_le_mul_of_nonneg_left cost (by positivity)), ?_⟩
  have part : I * (k/(4*s)) ≤ 2*cap C*W :=
    (Nat.mul_le_mul_left I (Nat.le_add_left _ _)).trans fits
  have floor := floorBound k (4*s) (by omega) rangeS
  have count : I*k ≤ 16*s*cap C*W := calc
    I*k ≤ I*(2*(4*s)*(k/(4*s))) := Nat.mul_le_mul_left _ floor
    _ = 8*s*(I*(k/(4*s))) := by ring
    _ ≤ 8*s*(2*cap C*W) := Nat.mul_le_mul_left _ part
    _ = 16*s*cap C*W := by ring
  calc
    (I : ℝ)*k ≤ 16*(s:ℝ)*cap C*W := by exact_mod_cast count
    _ ≤ 16*(s:ℝ)*(131072*(1+C))*W := by
      exact mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left (roundCap hc).2.2 (by positivity)) (by positivity)
    _ ≤ 16*(s:ℝ)*(131072*(1+C))*(K*S) :=
      mul_le_mul_of_nonneg_left cost (by positivity)
    _ = _ := by ring

/-- Apply CHECK-04 itself on the given lists, with the same charge vectors
and ONE fixed allocation already paying the unit edges. No independent
choice of a cheapest presentation or of a different path is made here.
C bounds squared load divided by the number of sources times d. -/
theorem fromWitness {P R A V : Type*} [Fintype P] [Fintype R] [Fintype A]
    [DecidableEq R] [NormedAddCommGroup V] [InnerProductSpace ℝ V] [DecidableEq V]
    (src : P → A) (inj : Function.Injective src)
    (E : P → Finset R) (lists : P → Finset V) (target : P → V)
    (charged : P → R → V) (paid : P → R → ℝ) (threshold : ℝ)
    (alloc : ∀ p, ∀ l ∈ E p, threshold < paid p l)
    (k s : ℕ) (hs : 0 < s) (hk : 4*s ≤ k) {d C K S : ℝ} (hd : 0 < d)
    (witness : ∀ p, DirectionCheck.Witness (E p) (lists p) k s d (target p) (charged p))
    (hc : 0 ≤ C)
    (normBudget : ∑ l, (∑ p, if l ∈ E p then ‖charged p l‖ else 0)^2 ≤
      C * (Fintype.card P : ℝ) * d)
    (cost : (Fintype.card A : ℝ) + Fintype.card R ≤ K*S) :
    ∃ M, QuotaCheck.Fits E M (k/(4*s)) (cap C) ∧
      (∀ p, ∀ l ∈ M p, threshold < paid p l) ∧
      Fintype.card P * (k/(4*s)) ≤ 2 * QuotaCheck.number M ∧
      (Fintype.card P : ℝ) * (2 * cap C + ((k/(4*s) : ℕ) : ℝ)) ≤ 2 * cap C * (K*S) ∧
      (Fintype.card P : ℝ) * k ≤ 2097152 * K * s * (1+C) * S := by
  have enough : 131072 * ∑ l, (∑ p, if l ∈ E p then ‖charged p l‖ else 0)^2 ≤
      cap C * (Fintype.card P : ℝ) * d := by
    calc
      _ ≤ 131072 * (C * (Fintype.card P : ℝ) * d) :=
        mul_le_mul_of_nonneg_left normBudget (by norm_num)
      _ = (131072*C) * (Fintype.card P : ℝ) * d := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right (roundCap hc).2.1 (by positivity)) hd.le
  obtain ⟨M, fits, count⟩ := DirectionCheck.certificate E lists target charged k s
    (k/(4*s)) (cap C) hs hk rfl hd witness enough
  have total := physical src inj fits count
  refine ⟨M, fits, fun p l hl => alloc p l ((fits.1 p).1 hl), count, ?_⟩
  exact charge hs hk hc total (by rw [Nat.cast_add]; exact cost)

noncomputable section
open scoped Classical

def d (n : ℕ) := 2*(n/6)
def m (n : ℕ) := n/3
def bits (n : ℕ) := Real.logb 2 n
def r (n : ℕ) := ⌈Real.logb 2 ((d n : ℝ)+1)⌉₊
def t (n : ℕ) := n/(3*r n)
def I (n : ℕ) := t n * m n
def k (n : ℕ) := ⌊(d n : ℝ)/(256*bits n)⌋₊
def dim (n : ℕ) := (n:ℝ)*(n+1)/2
def benchmark (n : ℕ) := dim n * Real.logb 2 (dim n)

theorem logBounds {n : ℕ} (hn : 6 ≤ n) :
    1 ≤ bits n ∧ 0 < r n ∧ (r n : ℝ) ≤ 2 * bits n ∧
    benchmark n ≤ 2 * (n:ℝ)^2 * bits n := by
  have h : (1:ℝ) < 2 := by norm_num
  have big : (6:ℝ) ≤ n := by exact_mod_cast hn
  have unit : 1 ≤ bits n := by
    calc
      _ = Real.logb 2 2 := (Real.logb_self_eq_one h).symm
      _ ≤ _ := Real.logb_le_logb_of_le h (by norm_num) (by linarith)
  have dx : 2 ≤ d n := by unfold d; omega
  have dl : (2:ℝ) ≤ d n := by exact_mod_cast dx
  have small : d n + 1 ≤ n := by unfold d; omega
  have limit : (d n : ℝ)+1 ≤ n := by exact_mod_cast small
  have lp := Real.logb_pos h (show (1:ℝ) < (d n : ℝ) + 1 by linarith)
  have ordered := Real.logb_le_logb_of_le h (by positivity) limit
  have pos : 0 < (r n : ℝ) := lt_of_lt_of_le lp (Nat.le_ceil _)
  refine ⟨unit, by exact_mod_cast pos, ?_, ?_⟩
  · unfold r
    change Real.logb 2 ((d n : ℝ)+1) ≤ bits n at ordered
    linarith [Nat.ceil_lt_add_one lp.le]
  · have dp : 0 < dim n := by unfold dim; positivity
    have dd : dim n ≤ (n:ℝ)^2 := by unfold dim; nlinarith
    have bd := Real.logb_le_logb_of_le h dp dd
    rw [Real.logb_pow] at bd
    norm_num at bd
    calc
      _ ≤ dim n * (2 * bits n) := mul_le_mul_of_nonneg_left bd dp.le
      _ ≤ (n:ℝ)^2 * (2 * bits n) := mul_le_mul_of_nonneg_right dd (by linarith)
      _ = _ := by ring

/-- All floor losses are bounded uniformly, including the smallest legal k. -/
theorem counts {n : ℕ} (hn : 6 ≤ n) (hk : 0 < k n) :
    (n:ℝ)^3 ≤ 221184 * bits n ^ 2 * ((I n : ℝ) * k n) := by
  obtain ⟨unit, rp, rr, _⟩ := logBounds hn
  have bp : 0 < bits n := by linarith
  have n₁ : (n:ℝ) ≤ 6 * d n := by
    exact_mod_cast (show n ≤ 6 * d n by unfold d; omega)
  have n₂ : (n:ℝ) ≤ 6 * m n := by
    exact_mod_cast (show n ≤ 6 * m n by unfold m; omega)
  have fits := Nat.floor_pos.mp hk
  have lim : 256 * bits n ≤ (d n : ℝ) := by
    simpa only [one_mul] using (le_div_iff₀ (by positivity : 0 < 256 * bits n)).mp fits
  have dn : (d n : ℝ) ≤ n := by exact_mod_cast (show d n ≤ n by unfold d; omega)
  have fit : (3:ℝ) * r n ≤ n := by linarith
  have ft := floorBound n (3*r n) (by omega) (by exact_mod_cast fit)
  have n₃ : (n:ℝ) ≤ 12 * bits n * t n := by
    calc
      _ ≤ 2*(3*(r n:ℝ))*t n := by unfold t; exact_mod_cast ft
      _ ≤ _ := mul_le_mul_of_nonneg_right (by linarith) (by positivity)
  have kbig : (1:ℝ) ≤ k n := by exact_mod_cast hk
  have f : (d n : ℝ) / (256 * bits n) < (k n : ℝ) + 1 := Nat.lt_floor_add_one _
  have ub := (div_le_iff₀ (by positivity : 0 < 256 * bits n)).mp
    (show (d n : ℝ) / (256 * bits n) ≤ 2 * k n by linarith)
  have n₄ : (n:ℝ) ≤ 3072 * bits n * k n := by linarith
  calc
    _ = (n:ℝ)*n*n := by ring
    _ ≤ 12*bits n*t n * (6*m n) * (3072*bits n*k n) :=
      mul_le_mul (mul_le_mul n₃ n₂ (by positivity) (by positivity)) n₄
        (by positivity) (by positivity)
    _ = _ := by unfold I; rw [Nat.cast_mul]; ring

abbrev Vec (n : ℕ) := EuclideanSpace ℝ (Fin (d n))

/-- Numerical data of ONE checked experiment, after the choices have
been made. The geometric construction and the proof that the payment
totals come from one legal split are external to this data type.
a,b are widths of the two replacement lifts. S is the original cost. -/
structure Experiment (n : ℕ) (S : ℝ) where
  a : ℕ
  b : ℕ
  K : ℝ
  C : ℝ
  s : ℕ
  nonnegS : 0 ≤ S
  posK : 0 < K
  nonnegC : 0 ≤ C
  allowed : a + b ≤ 2*n^3
  cost : (b : ℝ) + a ≤ K*S
  hs : 0 < s
  hk : 4*s ≤ k n
  src : Fin (I n) → Fin b
  inj : Function.Injective src
  E : Fin (I n) → Finset (Fin a)
  lists : Fin (I n) → Finset (Vec n)
  target : Fin (I n) → Vec n
  charged : Fin (I n) → Fin a → Vec n
  paid : Fin (I n) → Fin a → ℝ
  alloc : ∀ p, ∀ l ∈ E p, (2:ℝ)^((d n:ℝ)/256) < paid p l
  witness : ∀ p, DirectionCheck.Witness (E p) (lists p) (k n) s (d n : ℝ)
    (target p) (charged p)
  normBudget : ∑ l, (∑ p, if l ∈ E p then ‖charged p l‖ else 0)^2 ≤
    C * (I n : ℝ) * d n

def loss {n : ℕ} {S : ℝ} (w : Experiment n S) : ℝ := w.K * w.s * (1+w.C)

/-- Substitute the exact register sizes, including all floor losses. -/
theorem paidRate {n : ℕ} {S : ℝ} (hn : 6 ≤ n) (w : Experiment n S) :
    (n:ℝ)^3 ≤ 221184 * bits n ^ 2 * (2097152 * loss w * S) := by
  have hd : 0 < (d n : ℝ) := by
    exact_mod_cast (show 0 < d n by unfold d; omega)
  have pos := w.hs
  have hks := w.hk
  have hk : 0 < k n := by omega
  have hcost : (Fintype.card (Fin w.b) : ℝ) + Fintype.card (Fin w.a) ≤ w.K * S := by
    simpa only [Fintype.card_fin] using w.cost
  have bud : ∑ l, (∑ p, if l ∈ w.E p then ‖w.charged p l‖ else 0)^2 ≤
      w.C * (Fintype.card (Fin (I n)) : ℝ) * d n := by
    simpa only [Fintype.card_fin] using w.normBudget
  obtain ⟨_, _, _, _, _, lower⟩ := fromWitness w.src w.inj w.E w.lists w.target
    w.charged w.paid _ w.alloc (k n) w.s pos hks hd w.witness w.nonnegC bud hcost
  rw [Fintype.card_fin] at lower
  apply (counts hn hk).trans
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  unfold loss
  convert lower using 1
  ring

def factor : ℝ := 2 * 221184 * 2097152

/-- At any size with a putative benchmark upper bound the normalized
loss of every such experiment is bounded away from zero. -/
theorem lowWidth {n : ℕ} {S H u : ℝ} (hn : 6 ≤ n) (w : Experiment n S)
    (hh : 0 < H) (small : S ≤ H * benchmark n) (hu : loss w ≤ u) :
    1 ≤ factor * H * (u * bits n ^ 3 / (n:ℝ)) := by
  have np : (0:ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have bp : 0 < bits n := lt_of_lt_of_le zero_lt_one (logBounds hn).1
  have lu : 0 ≤ loss w := mul_nonneg
    (mul_nonneg w.posK.le (Nat.cast_nonneg _)) (add_nonneg zero_le_one w.nonnegC)
  have up := lu.trans hu
  have bound := small.trans (mul_le_mul_of_nonneg_left (logBounds hn).2.2.2 hh.le)
  rw [← mul_div_assoc, le_div_iff₀ np, one_mul]
  apply le_of_mul_le_mul_right _ (sq_pos_of_pos np)
  calc
    (n:ℝ)*(n:ℝ)^2 = (n:ℝ)^3 := by ring
    _ ≤ _ := paidRate hn w
    _ ≤ 221184 * bits n ^ 2 * (2097152 * u * (H * (2 * (n:ℝ)^2 * bits n))) :=
      mul_le_mul_of_nonneg_left (mul_le_mul (mul_le_mul_of_nonneg_left hu (by norm_num))
        bound w.nonnegS (by positivity)) (by positivity)
    _ = _ := by unfold factor; ring

/-- The original n³ restriction eventually costs nothing on low widths. -/
theorem fitsBudget (H : ℝ) (hh : 0 < H) :
    ∀ᶠ n : ℕ in atTop, H * benchmark n ≤ (n:ℝ)^3 := by
  have logtwo := Real.log_pos (show (1:ℝ) < 2 by norm_num)
  have tail := Real.isLittleO_log_id_atTop.bound (show 0 < Real.log 2 / (2*H) by positivity)
  have natcast : Tendsto (fun n : ℕ => (n:ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop 6, natcast.eventually tail] with n big h
  change ‖Real.log (n:ℝ)‖ ≤ Real.log 2 / (2*H) * ‖(n:ℝ)‖ at h
  have ab : |(n:ℝ)| = n := abs_of_nonneg (Nat.cast_nonneg n)
  rw [Real.norm_eq_abs, Real.norm_eq_abs, ab, div_mul_eq_mul_div] at h
  have aux := (le_div_iff₀ (show 0 < 2*H by positivity)).mp ((le_abs_self _).trans h)
  have small : (2*H)*bits n ≤ n := by
    rw [bits, Real.logb, ← mul_div_assoc, div_le_iff₀ logtwo]
    linarith
  calc
    _ ≤ H * (2 * (n:ℝ)^2 * bits n) :=
      mul_le_mul_of_nonneg_left (logBounds big).2.2.2 hh.le
    _ = 2 * H * bits n * (n:ℝ)^2 := by ring
    _ ≤ (n:ℝ)*(n:ℝ)^2 := mul_le_mul_of_nonneg_right small (by positivity)
    _ = _ := by ring

/-- Conditional only. The missing premise needs compatible data at EVERY
sufficiently large low-cost index, even if those indices are sparse.
Outside those indices the proposed loss bound can simply be zero. -/
theorem conditionalRate (S : ℕ → ℝ)
    (uniform : ∀ H : ℝ, 0 < H → ∃ u : ℕ → ℝ,
      Tendsto (fun n => u n * bits n ^ 3 / (n:ℝ)) atTop (𝓝 0) ∧
      ∀ᶠ n : ℕ in atTop, S n ≤ H * benchmark n → S n ≤ (n:ℝ)^3 →
        ∃ w : Experiment n (S n), loss w ≤ u n) :
    ∀ H : ℝ, 0 < H → ∀ᶠ n : ℕ in atTop, H * benchmark n < S n := by
  intro H hh
  obtain ⟨u, decay, supplied⟩ := uniform H hh
  have scaled : Tendsto (fun n => factor * H * (u n * bits n ^ 3 / (n:ℝ)))
      atTop (𝓝 0) := by simpa using decay.const_mul (factor * H)
  filter_upwards [eventually_ge_atTop 6, fitsBudget H hh, supplied,
    scaled.eventually (gt_mem_nhds (zero_lt_one : (0:ℝ) < 1))] with n hn hb give tiny
  by_contra! small
  obtain ⟨w,hu⟩ := give small (small.trans hb)
  exact (not_lt_of_ge (lowWidth hn w hh small hu)) tiny

end

#print axioms physical
#print axioms roundCap
#print axioms floorBound
#print axioms charge
#print axioms fromWitness
#print axioms logBounds
#print axioms counts
#print axioms paidRate
#print axioms lowWidth
#print axioms fitsBudget
#print axioms conditionalRate
end CapRate
