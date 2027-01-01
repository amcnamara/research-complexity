import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Scalar identities in the full-cube comparison. -/
namespace CountShift
noncomputable section

def cutoff (k : ℕ) := 8 + (4*k + 4)/5
def coeff (k : ℕ) : ℝ := 1/16 * (7/16)^k

theorem coeff_step (k : ℕ) :
    coeff k - 2*coeff (k+1) = coeff k / 8 ∧
    0 ≤ coeff (k+1) ∧ 0 ≤ 1/3 - 2*coeff (k+1) := by
  unfold coeff
  have ht : (7/16 : ℝ)^(k+1) ≤ 1 :=
    pow_le_one₀ (by norm_num) (by norm_num)
  exact ⟨by rw [pow_succ]; ring, by positivity, by linarith⟩

theorem budget (k : ℕ) :
    (4096 : ℝ) ≤ (7/16 : ℝ)^k * 3^cutoff k := by
  have hj : 40 + 4*k ≤ cutoff k * 5 := by unfold cutoff; omega
  have g : (1 : ℝ) ≤ ((7/16 : ℝ)^5 * 3^4)^k :=
    one_le_pow₀ (by norm_num)
  apply le_of_pow_le_pow_left₀ (n := 5) (by decide) (by positivity)
  rw [mul_pow, ← pow_mul, ← pow_mul]
  calc
    (4096 : ℝ)^5 ≤ 3^40 := by norm_num
    _ ≤ 3^40 * ((7/16 : ℝ)^5 * 3^4)^k := le_mul_of_one_le_right (by norm_num) g
    _ = (7/16 : ℝ)^(k*5) * 3^(40+4*k) := by
      rw [mul_pow, ← pow_mul, ← pow_mul, mul_comm k 5, pow_add]
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by norm_num) hj) (by positivity)

theorem reserve (k : ℕ) :
    (2:ℝ)^cutoff k * (2/3:ℝ)^cutoff k ≤
      coeff k / 8 * ((2:ℝ)^cutoff k)^2 / 32 := by
  unfold coeff
  rw [div_pow (2:ℝ) 3]
  have hb := budget k
  have h3 : 0 < (3:ℝ)^cutoff k := by positivity
  rw [← mul_div_assoc, div_le_iff₀ h3]
  nlinarith [mul_le_mul_of_nonneg_right hb (sq_nonneg ((2:ℝ)^cutoff k))]

def par (t : ℤ) : ℝ := ↑(t % 2)
def sq (t : ℤ) : ℝ := (t:ℝ)^2 - par t
def gap (B : ℤ → ℝ) (t u : ℤ) := B t + B u - B (t+u)
def pot (a : ℝ) (B : ℤ → ℝ) (t : ℤ) := a * sq t + B t
def remCost (k : ℕ) (B B' : ℤ → ℝ) (t : ℤ) :=
  coeff k / 8 * sq t - (B' t - B t)

/-- The two mixtures are arbitrary. C is the part of the new mixture above period two. -/
theorem merge (k : ℕ) (B B' C : ℤ → ℝ)
    (h : ∀ z, B' z = 1/3 * par z + C z) (t u : ℤ) :
    pot (coeff k) B t + pot (coeff k) B u - pot (coeff (k+1)) B' (t+u) =
      remCost k B B' t + remCost k B B' u + coeff (k+1) * sq (t-u) +
      (1/3 - 2*coeff (k+1)) * gap par t u + gap C t u := by
  have hp : par (t-u) = par (t+u) := by
    unfold par
    exact congrArg (fun z : ℤ => (z : ℝ)) (by omega)
  unfold pot remCost gap sq
  rw [hp, ← (coeff_step k).1, h, h, h]
  push_cast
  ring

/-- Nonnegative constant on every separated pair of intervals, including odd lags. -/
theorem farConstant (k : ℕ) (q g p : ℝ) (hq : q = (2:ℝ)^cutoff k)
    (hbig : 8 ≤ q) (hg : q / 4 ≤ g) (hp : p ≤ 1) :
    0 ≤ coeff k / 8 * (g^2 - p) - q * (2/3:ℝ)^cutoff k := by
  have hgap : q^2 / 32 ≤ g^2 - p := by
    nlinarith [sq_nonneg (q - 8), mul_nonneg (show 0 ≤ g-q/4 by linarith)
      (show 0 ≤ g+q/4 by linarith)]
  have hm := mul_le_mul_of_nonneg_left hgap (show 0 ≤ coeff k / 8 by
    unfold coeff; positivity)
  have hr := reserve k
  rw [← hq] at hr
  linarith

theorem farSplit (c g p z w price change : ℝ) :
    c*((g+z+w)^2-p)-change =
      (price-change) + (c*(g^2-p)-price) + c*(2*g*z+z^2) +
        c*(2*g*w+w^2) + 2*c*z*w := by ring

/-- Use integer residues for the dyadic distance. -/
def circ (j : ℕ) (t : ℤ) : ℝ :=
  ↑(min (t % (2^j)) ((2:ℤ)^j - t % (2^j)))

/-- This is the successive-increment form of the mixture, starting at period one. -/
def mix : ℕ → ℤ → ℝ
  | 0, _ => 0
  | j+1, t => mix j t + (2/3:ℝ)^j * (circ (j+1) t - circ j t)

lemma liftResidue (t m : ℤ) (hm : 0 < m) :
    t % (2*m) = t % m ∨ t % (2*m) = t % m + m := by
  have hm' : 0 < 2*m := by omega
  have he := Int.emod_emod_of_dvd t (show m ∣ 2*m from dvd_mul_left m 2)
  have hlo := Int.emod_nonneg t hm'.ne'
  have hhi := Int.emod_lt_of_pos t hm'
  by_cases h : t % (2*m) < m
  · left
    exact (Int.emod_eq_of_lt hlo h).symm.trans he
  · right
    have hf := Int.emod_eq_of_lt (show 0 ≤ t % (2*m) - m by omega)
      (show t % (2*m) - m < m by omega)
    rw [Int.sub_emod, he, Int.emod_self, sub_zero,
      Int.emod_emod_of_dvd t (dvd_refl m)] at hf
    omega

theorem circStep (j : ℕ) (t : ℤ) :
    circ j t ≤ circ (j+1) t ∧
    (t % (2^j) = 0 → t % (2^(j+1)) ≠ 0 → circ (j+1) t - circ j t = (2:ℝ)^j) := by
  unfold circ
  rw [pow_succ']
  have hm : 0 < (2:ℤ)^j := by positivity
  have hlo := Int.emod_nonneg t hm.ne'
  have hhi := Int.emod_lt_of_pos t hm
  have hl := liftResidue t _ hm
  constructor
  · rw [Int.cast_le]
    omega
  · intro h0 h1
    rw [← Int.cast_sub, ← Int.cast_ofNat (R := ℝ) (n := 2), ← Int.cast_pow, Int.cast_inj]
    norm_num
    omega

theorem mixBound (j : ℕ) (t : ℤ) :
    0 ≤ mix j t ∧ (t % (2^j) ≠ 0 → 1 ≤ mix j t) := by
  induction j with
  | zero => simp [mix]
  | succ j ih =>
    rw [mix]
    have h := circStep j t
    have h0 := mul_nonneg (show 0 ≤ (2/3:ℝ)^j by positivity) (sub_nonneg.mpr h.1)
    refine ⟨add_nonneg ih.1 h0, ?_⟩
    intro hne
    by_cases hz : t % (2^j) = 0
    · rw [h.2 hz hne, ← mul_pow]
      exact le_add_of_nonneg_of_le ih.1 (one_le_pow₀ (by norm_num))
    · exact le_add_of_le_of_nonneg (ih.2 hz) h0

theorem sqNonneg (t : ℤ) : 0 ≤ sq t := by
  unfold sq par
  have h : t % 2 ≤ t^2 := by
    rcases lt_trichotomy t 0 with h | h | h
    · nlinarith [show t ≤ -1 by omega, show t % 2 ≤ 1 by omega]
    · simp [h]
    · nlinarith [show 1 ≤ t by omega, show t % 2 ≤ 1 by omega]
  exact sub_nonneg.mpr (by exact_mod_cast h)

theorem wholePeriod (k : ℕ) (t : ℤ) (ht : t ≠ 0) (h : t % (2^cutoff k) = 0) :
    1 ≤ coeff k * sq t := by
  obtain ⟨z, hz⟩ := Int.dvd_of_emod_eq_zero h
  have hn : z ≠ 0 := by intro he; apply ht; rw [hz, he, mul_zero]
  have hp : par t = 0 := by
    have he : (2:ℤ) ∣ t := by
      rw [hz]
      exact dvd_mul_of_dvd_left (dvd_pow_self _ (show cutoff k ≠ 0 by unfold cutoff; omega)) _
    simp [par, Int.emod_eq_zero_of_dvd he]
  have hz2 : (1:ℝ) ≤ (z:ℝ)^2 := by
    have hi : 1 ≤ z^2 := by
      rcases show z ≤ -1 ∨ 1 ≤ z by omega with h1 | h1 <;> nlinarith
    exact_mod_cast hi
  have h1 : 1 ≤ (2:ℝ)^cutoff k * (2/3:ℝ)^cutoff k := by
    rw [← mul_pow]
    exact one_le_pow₀ (by norm_num)
  have h2 : 1 ≤ coeff k * ((2:ℝ)^cutoff k)^2 := by linarith [reserve k]
  unfold sq
  rw [hp, hz, sub_zero]
  push_cast
  rw [mul_pow, ← mul_assoc]
  exact one_le_mul_of_one_le_of_one_le h2 hz2

theorem root (k : ℕ) (t : ℤ) (ht : t ≠ 0) :
    1 ≤ pot (coeff k) (mix (cutoff k)) t := by
  unfold pot
  have h := mixBound (cutoff k) t
  by_cases he : t % (2^cutoff k) = 0
  · exact le_add_of_le_of_nonneg (wholePeriod k t ht he) h.1
  · exact le_add_of_nonneg_of_le
      (mul_nonneg (by unfold coeff; positivity) (sqNonneg t)) (h.2 he)

theorem leaf (t : ℤ) (h : -1 ≤ t) (h' : t ≤ 1) :
    pot (coeff 0) (mix (cutoff 0)) t = |(t:ℝ)| := by
  interval_cases t <;> norm_num [pot, mix, cutoff, circ, sq, par]

#print axioms CountShift.root
#print axioms CountShift.leaf
#print axioms CountShift.coeff_step
#print axioms CountShift.reserve
#print axioms CountShift.merge
#print axioms CountShift.farConstant
#print axioms CountShift.farSplit

end
end CountShift

/- From paid local merges to one square. Width follows the label convention
   of tp-shift/Blocks.lean, with real upper bounds to express the summable rate. -/
namespace CountTree
noncomputable section

variable {I J : Type}

def Width (M : I → J → ℝ) (r : ℝ) : Prop :=
  ∃ (T : Type) (_ : Fintype T), (Fintype.card T : ℝ) ≤ r ∧
    ∃ (u : T → I → ℝ) (v : T → J → ℝ),
    (∀ t x, 0 ≤ u t x) ∧ (∀ t y, 0 ≤ v t y) ∧
    ∀ x y, M x y = ∑ t, u t x * v t y

variable {A B : I → J → ℝ} {r s : ℝ}

theorem Width.mono (ha : Width A r) (h : r ≤ s) : Width A s := by
  obtain ⟨T, ht, hc, w⟩ := ha
  exact ⟨T, ht, hc.trans h, w⟩

theorem Width.pull {U V : Type} (ha : Width A r) (f : U → I) (g : V → J) :
    Width (fun x y => A (f x) (g y)) r := by
  obtain ⟨T, ht, hc, u, v, hu, hv, he⟩ := ha
  exact ⟨T, ht, hc, fun t x => u t (f x), fun t y => v t (g y),
    fun t x => hu t (f x), fun t y => hv t (g y), fun x y => he (f x) (g y)⟩

theorem Width.add (ha : Width A r) (hb : Width B s) :
    Width (fun x y => A x y + B x y) (r+s) := by
  obtain ⟨T, ht, hc, u, v, hu, hv, he⟩ := ha
  obtain ⟨U, hs, hd, p, q, hp, hq, hf⟩ := hb
  refine ⟨T ⊕ U, inferInstance, ?_, Sum.elim u p, Sum.elim v q, ?_, ?_, ?_⟩
  · rw [Fintype.card_sum, Nat.cast_add]
    exact add_le_add hc hd
  · rintro (t | t) x
    exacts [hu t x, hp t x]
  · rintro (t | t) y
    exacts [hv t y, hq t y]
  · intro x y
    dsimp only
    rw [he, hf, Fintype.sum_sum_type]
    rfl

theorem Width.square (ha : Width A r) :
    Width (fun (x : I × I) (y : J × J) => A x.1 y.1 * A x.2 y.2) (r^2) := by
  obtain ⟨T, ht, hc, u, v, hu, hv, he⟩ := ha
  refine ⟨T × T, inferInstance, ?_, fun t x => u t.1 x.1 * u t.2 x.2,
    fun t y => v t.1 y.1 * v t.2 y.2, ?_, ?_, ?_⟩
  · rw [Fintype.card_prod, Nat.cast_mul, sq]
    exact mul_self_le_mul_self (by positivity) hc
  · exact fun t x => mul_nonneg (hu _ _) (hu _ _)
  · exact fun t y => mul_nonneg (hv _ _) (hv _ _)
  · intro x y
    dsimp only
    rw [he, he, Fintype.sum_prod_type, Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro t _
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro u _
    ring

theorem Width.score {m : ℕ} (f : I → ℕ) (hf : ∀ x, f x ≤ m)
    (v : ℕ → J → ℝ) (h : ∀ x y, 0 ≤ v (f x) y) :
    Width (fun x y => v (f x) y) (m+1) := by
  refine ⟨Fin (m+1), inferInstance, by simp,
    fun t x => if (⟨f x, Nat.lt_succ_of_le (hf x)⟩ : Fin (m+1)) = t then 1 else 0,
    fun t y => max (v t.val y) 0, ?_, fun _ _ => le_max_right _ _, ?_⟩
  · intro t x
    dsimp only
    split <;> norm_num
  · intro x y
    simp [ite_mul, max_eq_left (h x y)]

def Word : ℕ → Type
  | 0 => Bool
  | k+1 => Word k × Word k

def cnt : (k : ℕ) → Word k → ℕ
  | 0, x => (x : Bool).toNat
  | k+1, x => cnt k x.1 + cnt k x.2

def dist : (k : ℕ) → Word k → Word k → ℝ
  | 0, x, y => if @BEq.beq Bool _ x y then 0 else 1
  | k+1, x, y => dist k x.1 y.1 + dist k x.2 y.2

theorem cnt_le (k : ℕ) (x : Word k) : cnt k x ≤ 2^k := by
  induction k with
  | zero => change Bool at x; cases x <;> decide
  | succ k ih =>
    rw [cnt, pow_succ, mul_two]
    exact Nat.add_le_add (ih _) (ih _)

abbrev Potential := ℕ → ℕ → ℕ → ℝ
def node (d : Potential) (k : ℕ) (x y : Word k) := d k (cnt k x) (cnt k y)
def loss (d : Potential) (k : ℕ) (x y : Word (k+1)) :=
  node d k x.1 y.1 + node d k x.2 y.2 - node d (k+1) x y

def localCost (b : ℝ) (k : ℕ) := b * 2^k * (k+1) * (9/10)^k
def total (b : ℝ) (k : ℕ) := b * 2^k * (50 - (5*k+50)*(9/10)^k)

theorem step (b : ℝ) (k : ℕ) :
    total b k + total b k + localCost b k = total b (k+1) := by
  unfold total localCost
  push_cast
  rw [pow_succ, pow_succ]
  ring

theorem total_le (b : ℝ) (hb : 0 ≤ b) (k : ℕ) : total b k ≤ 50 * b * 2^k := by
  unfold total
  have h : 0 ≤ b * 2^k * ((5*(k:ℝ)+50)*(9/10)^k) := by positivity
  linarith

variable {d : Potential} {b : ℝ}
variable (leaf : ∀ x y, node d 0 x y = dist 0 x y)
variable (paid : ∀ i, Width (loss d i) (localCost b i))

include leaf paid in
theorem telescope (k : ℕ) :
    Width (fun x y => dist k x y - node d k x y) (total b k) := by
  induction k with
  | zero =>
    refine ⟨Empty, inferInstance, by simp [total], fun _ _ => 0, fun _ _ => 0,
      by simp, by simp, ?_⟩
    intro x y
    simp [leaf]
  | succ k ih =>
    have w := ((ih.pull (@Prod.fst (Word k) (Word k)) (@Prod.fst (Word k) (Word k))).add
      (ih.pull (@Prod.snd (Word k) (Word k)) (@Prod.snd (Word k) (Word k)))).add (paid k)
    rw [step] at w
    convert w using 1
    funext x y
    rw [dist]
    unfold loss
    ring

/- Disjoint count values across the cut suffice. Both copies have the same real shift. -/
include leaf paid in
theorem cutSquare (hb : 0 ≤ b) (k : ℕ) (f : I → Word k) (g : J → Word k)
    (gap : ∀ a c, a ≠ c → 1 ≤ d k a c)
    (cut : ∀ x y, cnt k (f x) ≠ cnt k (g y)) (e : ℝ) (he : e ≤ 1) :
    Width (fun (x : I × I) (y : J × J) =>
      (dist k (f x.1) (g y.1) - e) * (dist k (f x.2) (g y.2) - e))
      ((50*b*2^k + ((2:ℝ)^k+1))^2) := by
  apply Width.square (A := fun x y => dist k (f x) (g y) - e)
  have h := ((telescope leaf paid k).mono (total_le b hb k)).pull f g
  have w := h.add (Width.score (fun x => cnt k (f x)) (fun x => cnt_le k (f x))
    (fun a y => d k a (cnt k (g y)) - e)
    (fun x y => sub_nonneg.mpr (he.trans (gap _ _ (cut x y)))))
  push_cast at w
  convert w using 1
  funext x y
  unfold node
  ring

open CountShift

def price (k a c : ℕ) : ℝ := pot (coeff k) (mix (cutoff k)) ((a:ℤ) - c)

theorem leafPrice (x y : Word 0) : node price 0 x y = dist 0 x y := by
  unfold node price
  rw [CountShift.leaf]
  all_goals
    change Bool at x y
    cases x <;> cases y <;> norm_num [cnt, dist, Bool.toNat]

/-- The remaining hypothesis is the local product bound at each merge. -/
theorem weightSquare (hb : 0 ≤ b)
    (localBound : ∀ i, Width (loss price i) (localCost b i))
    (k : ℕ) (f : I → Word k) (g : J → Word k)
    (cut : ∀ x y, cnt k (f x) ≠ cnt k (g y)) (e : ℝ) (he : e ≤ 1) :
    Width (fun (x : I × I) (y : J × J) =>
      (dist k (f x.1) (g y.1) - e) * (dist k (f x.2) (g y.2) - e))
      ((50*b*2^k + ((2:ℝ)^k+1))^2) := by
  apply cutSquare leafPrice localBound hb k f g _ cut e he
  intro a c h
  exact root _ _ (sub_ne_zero.mpr (by exact_mod_cast h))

#print axioms CountTree.telescope
#print axioms CountTree.weightSquare

end
end CountTree
