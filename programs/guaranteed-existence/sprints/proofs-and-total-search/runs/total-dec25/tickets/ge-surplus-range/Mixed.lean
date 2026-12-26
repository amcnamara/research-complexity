import Mathlib.Data.Fintype.Perm
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Data.Real.Sqrt
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! A row-averaging proof of normalized permanent control over the reals
and its application to omitted means versus selected centered norms. -/
noncomputable section
namespace Mixed
open Finset Equiv
variable {I : Type} [Fintype I] [DecidableEq I]

abbrev Table (ι : Type) := ι → ι → ℝ

def term (A : Table I) (σ : Perm I) := ∏ i, Real.sqrt (A i (σ i))
def score (A : Table I) := ∑ σ, term A σ
def energy (A : Table I) := ∑ i, ∑ j, A i j ^ 2
def smooth (A : Table I) (τ : Perm I) : Table I :=
  fun i j => (A i j + A (τ i) j) / 2

lemma pair {a b c d : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) :
    √a * √d + √b * √c ≤ 2 * (√((a+b)/2) * √((c+d)/2)) := by
  have h : (√a * √d + √b * √c)^2 ≤ (2 * (√((a+b)/2) * √((c+d)/2)))^2 := by
    calc
      _ ≤ (√a ^ 2 + √b ^ 2) * (√c ^ 2 + √d ^ 2) := by
        nlinarith only [sq_nonneg (√a * √c - √b * √d)]
      _ = _ := by
        rw [Real.sq_sqrt ha, Real.sq_sqrt hb, Real.sq_sqrt hc, Real.sq_sqrt hd,
            mul_pow, mul_pow, Real.sq_sqrt (by positivity), Real.sq_sqrt (by positivity)]
        ring
  exact le_of_sq_le_sq h (by positivity)

lemma smoothTerm (A : Table I) (hA : 0 ≤ A) (σ : Perm I) {a b : I} (hab : a ≠ b) :
    term A σ + term A (σ * swap a b) ≤ 2 * term (smooth A (swap a b)) σ := by
  let S := (univ.erase a).erase b
  have split (f : I → ℝ) : ∏ i, f i = f a * f b * ∏ i ∈ S, f i := by
    rw [mul_assoc, show S = (univ.erase a).erase b from rfl, mul_prod_erase _ _ (by simp [Ne.symm hab] : b ∈ univ.erase a),
        mul_prod_erase _ _ (mem_univ a)]
  have same (i : I) (hi : i ∈ S) : swap a b i = i :=
    swap_apply_of_ne_of_ne (mem_erase.mp (mem_erase.mp hi).2).1 (mem_erase.mp hi).1
  have h1 : (∏ i ∈ S, Real.sqrt (A i ((σ * swap a b) i))) =
      ∏ i ∈ S, Real.sqrt (A i (σ i)) := by
    refine prod_congr rfl fun i hi => ?_
    rw [Perm.mul_apply, same i hi]
  have h2 : (∏ i ∈ S, Real.sqrt (smooth A (swap a b) i (σ i))) =
      ∏ i ∈ S, Real.sqrt (A i (σ i)) := by
    refine prod_congr rfl fun i hi => ?_
    unfold smooth
    rw [same i hi, add_self_div_two]
  unfold term
  rw [split, split (fun i => Real.sqrt (A i ((σ * swap a b) i))),
      split (fun i => Real.sqrt (smooth A (swap a b) i (σ i))),
      h1, h2, ← add_mul, ← mul_assoc]
  refine mul_le_mul_of_nonneg_right ?_ (prod_nonneg fun i _ => Real.sqrt_nonneg _)
  simp only [smooth, Perm.mul_apply, swap_apply_left, swap_apply_right]
  rw [add_comm (A b (σ b)), mul_comm (√(A a (σ b)))]
  exact pair (hA a (σ a)) (hA b (σ a)) (hA a (σ b)) (hA b (σ b))

lemma smoothScore (A : Table I) (hA : 0 ≤ A) {a b : I} (hab : a ≠ b) :
    score A ≤ score (smooth A (swap a b)) := by
  have h := sum_le_sum (s := univ) (fun σ _ => smoothTerm A hA σ hab)
  rw [sum_add_distrib, ← mul_sum] at h
  have h' : ∑ σ, term A (σ * swap a b) = score A :=
    Equiv.sum_comp (Equiv.mulRight (swap a b)) (term A)
  rw [h'] at h
  unfold score at *
  linarith

omit [DecidableEq I] in
lemma lowerEnergy (A : Table I) (τ : Perm I) (a j : I) (h : A a j ≠ A (τ a) j) :
    energy (smooth A τ) < energy A := by
  have le (i k : I) : smooth A τ i k ^ 2 ≤ (A i k ^ 2 + A (τ i) k ^ 2) / 2 := by
    unfold smooth
    nlinarith [sq_nonneg (A i k - A (τ i) k)]
  calc
    _ < ∑ i, ∑ k, (A i k ^ 2 + A (τ i) k ^ 2) / 2 := by
      refine sum_lt_sum (fun i _ => sum_le_sum fun k _ => le i k) ?_
      refine ⟨a, mem_univ _, sum_lt_sum (fun k _ => le a k) ⟨j, mem_univ _, ?_⟩⟩
      unfold smooth
      nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr h)]
    _ = _ := by
      simp_rw [div_eq_mul_inv, ← sum_mul, sum_add_distrib]
      rw [Equiv.sum_comp τ (fun i => ∑ k, A i k ^ 2), ← div_eq_mul_inv, add_self_div_two]
      rfl


def feasible (ι : Type) [Fintype ι] : Set (Table ι) :=
  {A | 0 ≤ A ∧ ∀ i, ∑ j, A i j ≤ (Fintype.card ι : ℝ)}

omit [DecidableEq I] in
lemma compact : IsCompact (feasible I) := by
  have closed : IsClosed (feasible I) := by
    have eq : feasible I = Set.Ici 0 ∩
        ⋂ i : I, {A : Table I | ∑ j, A i j ≤ (Fintype.card I : ℝ)} := by
      ext A
      simp [feasible]
    rw [eq]
    exact isClosed_Ici.inter (isClosed_iInter fun i =>
      isClosed_le (continuous_finset_sum _ fun j _ =>
        (continuous_apply j).comp (continuous_apply i)) continuous_const)
  apply IsCompact.of_isClosed_subset (s := Set.Icc (0 : Table I)
    (fun _ _ => (Fintype.card I : ℝ))) isCompact_Icc closed
  intro A h
  exact ⟨h.1, fun i j => le_trans
    (single_le_sum (f := A i) (fun k _ => h.1 i k) (mem_univ j)) (h.2 i)⟩

omit [DecidableEq I] in
lemma smoothFeasible (A : Table I) (h : A ∈ feasible I) (τ : Perm I) :
    smooth A τ ∈ feasible I := by
  refine ⟨fun i j => div_nonneg (add_nonneg (h.1 i j) (h.1 (τ i) j)) (by norm_num), ?_⟩
  intro i
  unfold smooth
  simp_rw [div_eq_mul_inv, ← sum_mul, sum_add_distrib]
  linarith [h.2 i, h.2 (τ i)]

lemma identical [Nonempty I] (A : Table I) (h : A ∈ feasible I)
    (equal : ∀ i k j, A i j = A k j) : score A ≤ (Fintype.card (Perm I) : ℝ) := by
  obtain ⟨a⟩ := ‹Nonempty I›
  have hb : ∏ j, A a j ≤ 1 := by
    calc
      _ ≤ ∏ j, Real.exp (A a j - 1) := by
        apply prod_le_prod (fun j _ => h.1 a j)
        intro j _
        simpa only [sub_add_cancel] using Real.add_one_le_exp (A a j - 1)
      _ ≤ 1 := by
        rw [← Real.exp_sum, Real.exp_le_one_iff, sum_sub_distrib]
        simpa using sub_nonpos.mpr (h.2 a)
  have ht (σ : Perm I) : term A σ ≤ 1 := by
    apply le_of_sq_le_sq _ (by norm_num)
    unfold term
    rw [← prod_pow, one_pow]
    calc
      _ = ∏ i, A a (σ i) := prod_congr rfl fun i _ =>
        (Real.sq_sqrt (h.1 i (σ i))).trans (equal i a (σ i))
      _ ≤ _ := (Equiv.prod_comp σ (A a)).le.trans hb
  simpa [score] using sum_le_card_nsmul univ (term A) 1 (fun σ _ => ht σ)

/-- Normalized real permanent bound, with squared entries as data. -/
theorem normalized [Nonempty I] (A : Table I) (h : A ∈ feasible I) :
    score A ≤ (Fintype.card (Perm I) : ℝ) := by
  have hc : Continuous (score (I := I)) := by
    refine continuous_finset_sum _ fun σ _ => continuous_finset_prod _ fun i _ => ?_
    exact Real.continuous_sqrt.comp ((continuous_apply (σ i)).comp (continuous_apply i))
  have he : Continuous (energy (I := I)) := by
    refine continuous_finset_sum _ fun i _ => continuous_finset_sum _ fun j _ => ?_
    exact ((continuous_apply j).comp (continuous_apply i)).pow 2
  obtain ⟨X, hx, hmax⟩ := compact.exists_isMaxOn ⟨A, h⟩ hc.continuousOn
  have hs := (compact (I := I)).inter_right (isClosed_eq hc (continuous_const (y := score X)))
  obtain ⟨Y, hy, hmin⟩ := hs.exists_isMinOn ⟨X, hx, rfl⟩ he.continuousOn
  have eq : score Y = score X := hy.2
  apply le_trans (show score A ≤ score Y by rw [eq]; exact hmax h)
  apply identical Y hy.1
  intro a b j
  by_contra hne
  have hab : a ≠ b := fun e => hne (e ▸ rfl)
  have hfeas := smoothFeasible Y hy.1 (swap a b)
  have hscore : score (smooth Y (swap a b)) = score X :=
    (hmax hfeas).antisymm (eq.ge.trans (smoothScore Y hy.1.1 hab))
  have hlt := lowerEnergy Y (swap a b) a j (by rwa [swap_apply_left])
  exact (not_le_of_gt hlt) (hmin ⟨hfeas, hscore⟩)

#print axioms normalized


/-- Exact slack in one row of the second permanent. -/
lemma slot (x r : ℝ) (hr : 0 ≤ r) (h : r < 1) :
    r * ((1+x)/(1+r))^2 + (1-r) * ((1-x^2)/(1-r^2)) ≤ 1 := by
  have hp : 0 < 1+r := by linarith
  have ht : 0 < 1-r^2 := by nlinarith
  calc
    _ = 1 - ((x-r)/(1+r))^2 := by
      field_simp
      ring
    _ ≤ _ := sub_le_self _ (sq_nonneg _)

def raw (x : I → ℝ) (i : I) (b : Prop) [Decidable b] :=
  if b then 1 + x i else √(1 - x i ^ 2)

def factor (r : ℝ) (J : Finset I) (j : I) :=
  if j ∈ J then 1+r else √(1-r^2)

def sqTable (x : I → ℝ) (r : ℝ) (J : Finset I) : Table I := fun i j =>
  if j ∈ J then ((1+x i)/(1+r))^2 else (1-x i^2)/(1-r^2)

lemma sqFeasible (x : I → ℝ) (hx : ∀ i, |x i| ≤ 1)
    (J : Finset I) (r : ℝ) (hr : 0 ≤ r) (ht : r < 1)
    (hk : (J.card : ℝ) = (Fintype.card I : ℝ) * r) :
    sqTable x r J ∈ feasible I := by
  refine ⟨?_, ?_⟩
  · intro i j
    change 0 ≤ if j ∈ J then _ else _
    split
    · exact sq_nonneg _
    · exact div_nonneg (sub_nonneg.mpr ((sq_le_one_iff_abs_le_one _).mpr (hx i)))
        (by nlinarith)
  · intro i
    unfold sqTable
    have hf : univ.filter (fun j => j ∉ J) = Jᶜ := by ext; simp
    rw [sum_ite, filter_mem_eq_inter, univ_inter, hf, sum_const, sum_const, nsmul_eq_mul,
      nsmul_eq_mul, card_compl, Nat.cast_sub (card_le_univ J), hk]
    have e := mul_le_mul_of_nonneg_left (slot (x i) r hr ht)
      (Nat.cast_nonneg (Fintype.card I) : (0:ℝ) ≤ _)
    linarith

lemma mixedPerm [Nonempty I] (x : I → ℝ) (hx : ∀ i, |x i| ≤ 1)
    (J : Finset I) (r : ℝ) (hr : 0 ≤ r) (ht : r < 1)
    (hk : (J.card : ℝ) = (Fintype.card I : ℝ) * r) :
    (∑ σ : Perm I, ∏ i, raw x i (σ i ∈ J)) ≤
      (Fintype.card (Perm I) : ℝ) * ((1+r)^J.card * √(1-r^2)^(Fintype.card I-J.card)) := by
  have hp : 0 < 1+r := by linarith
  have hu : 0 < 1-r^2 := by nlinarith
  have f (i j : I) : raw x i (j ∈ J) =
      √(sqTable x r J i j) * factor r J j := by
    unfold raw sqTable factor
    by_cases h : j ∈ J
    · simp only [if_pos h, Real.sqrt_sq_eq_abs]
      rw [abs_of_nonneg (div_nonneg (by linarith [(abs_le.mp (hx i)).1]) hp.le),
        div_mul_cancel₀ _ hp.ne']
    · simp only [if_neg h]
      rw [Real.sqrt_div (sub_nonneg.mpr ((sq_le_one_iff_abs_le_one _).mpr (hx i))),
        div_mul_cancel₀ _ (Real.sqrt_pos.mpr hu).ne']
  have hprod : ∏ j, factor r J j = (1+r)^J.card * √(1-r^2)^(Fintype.card I-J.card) := by
    have hf : univ.filter (fun j => j ∉ J) = Jᶜ := by ext; simp
    unfold factor
    rw [prod_ite, filter_mem_eq_inter, univ_inter, hf, prod_const, prod_const, card_compl]
  have eq (σ : Perm I) : (∏ i, raw x i (σ i ∈ J)) =
      term (sqTable x r J) σ * ((1+r)^J.card * √(1-r^2)^(Fintype.card I-J.card)) := by
    simp_rw [f, prod_mul_distrib, Equiv.prod_comp σ (factor r J), hprod]
    rfl
  simp_rw [eq, ← sum_mul]
  exact mul_le_mul_of_nonneg_right (normalized _ (sqFeasible x hx J r hr ht hk))
    (by positivity)


lemma sumSlots (x : I → ℝ) (k : ℕ) (σ : Perm I) :
    ∑ J ∈ powersetCard k univ, ∏ i, raw x i (σ i ∈ J) =
    ∑ J ∈ powersetCard k univ, (∏ i ∈ J, (1+x i)) * ∏ i ∈ Jᶜ, √(1-x i^2) := by
  refine sum_bij' (fun J _ => J.map σ.symm.toEmbedding) (fun J _ => J.map σ.toEmbedding)
    ?_ ?_ ?_ ?_ ?_
  · intro J h
    simp [show J.card = k from (mem_powersetCard.mp h).2]
  · intro J h
    simp [show J.card = k from (mem_powersetCard.mp h).2]
  · intro J _
    ext
    simp only [mem_map_equiv, symm_symm, apply_symm_apply]
  · intro J _
    ext
    simp only [mem_map_equiv, symm_symm, symm_apply_apply]
  · intro J _
    have h : univ.filter (fun i => σ i ∈ J) = J.map σ.symm.toEmbedding := by
      ext
      simp [mem_map_equiv]
    have h' : univ.filter (fun i => σ i ∉ J) = (J.map σ.symm.toEmbedding)ᶜ := by
      ext
      simp [mem_map_equiv]
    unfold raw
    rw [prod_ite, h, h']

/-- The full mixed estimate (4), without division by a binomial coefficient. -/
theorem mixed [Nonempty I] (x : I → ℝ) (hx : ∀ i, |x i| ≤ 1)
    (k : ℕ) (r : ℝ) (hr : 0 ≤ r) (ht : r < 1)
    (hk : (k : ℝ) = (Fintype.card I : ℝ) * r) :
    ∑ J ∈ powersetCard k univ, (∏ i ∈ J, (1+x i)) * ∏ i ∈ Jᶜ, √(1-x i^2) ≤
      ((Fintype.card I).choose k : ℝ) * ((1+r)^k * √(1-r^2)^(Fintype.card I-k)) := by
  have h := sum_le_sum (s := powersetCard k (univ : Finset I))
    (g := fun _ => (Fintype.card (Perm I) : ℝ) * ((1+r)^k * √(1-r^2)^(Fintype.card I-k)))
    (f := fun J => ∑ σ : Perm I, ∏ i, raw x i (σ i ∈ J))
    (fun J hJ => by
      have he := (mem_powersetCard.mp hJ).2
      simpa only [he] using mixedPerm x hx J r hr ht (by rw [he, hk]))
  rw [sum_comm] at h
  simp_rw [sumSlots, sum_const, card_powersetCard, card_univ, nsmul_eq_mul] at h
  rw [mul_left_comm ((Fintype.card I).choose k : ℝ)] at h
  exact le_of_mul_le_mul_left h (by exact_mod_cast Fintype.card_pos (α := Perm I))

#print axioms mixed


/-- A perturbation of a collision slice vanishing on every proper
subproduct can change the two complementary box masses only in tandem. -/
theorem complement {Ω : Type} [Fintype Ω] (w : Ω → ℝ) (f : I → Ω → ℝ)
    (h : ∀ S : Finset I, S ≠ univ → (∑ y, w y * ∏ i ∈ S, f i y) = 0) :
    ∑ y, w y * ∏ i, (1 - f i y) =
      (-1 : ℝ) ^ Fintype.card I * ∑ y, w y * ∏ i, f i y := by
  have e (y : Ω) : (∏ i, (1 - f i y)) =
      ∑ S : Finset I, (-1 : ℝ)^S.card * ∏ i ∈ S, f i y := by
    simp_rw [sub_eq_neg_add, Fintype.prod_add, prod_const_one, mul_one, prod_neg]
  simp_rw [e, mul_sum]
  rw [sum_comm, sum_eq_single (univ : Finset I)]
  · rw [card_univ]
    exact sum_congr rfl fun y _ => by ring
  · intro S _ hs
    calc
      _ = (-1 : ℝ)^S.card * (∑ y, w y * ∏ i ∈ S, f i y) := by
        rw [mul_sum]
        exact sum_congr rfl fun y _ => by ring
      _ = 0 := by rw [h S hs, mul_zero]
  · simp

#print axioms complement


/-- The two conditional contributions in the convolution induction.
The slack is a sum of two squares with nonnegative weights. -/
theorem convolutionStep (a b q A B C D : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hs : a + b ≤ q) :
    (1-(a+b)/q)*A^2*C^2 + ((a+b)/q)*((a*B*C+b*A*D)/(a+b))^2 ≤
    ((1-a/q)*A^2 + a/q*B^2)*((1-b/q)*C^2 + b/q*D^2) := by
  have h : 0 < q := by linarith
  apply sub_nonneg.mp
  have hn : 0 ≤ q-(a+b) := sub_nonneg.mpr hs
  convert (show 0 ≤ a*b/q^2 * ((A*C-B*D)^2 +
            (q-(a+b))/(a+b) * (B*C-A*D)^2) by positivity) using 1
  field_simp
  ring

/-- Completing the square in (11). Here Y is a second moment
bounded below by the squared mean up to a nonnegative error E. -/
theorem penalty (n k μ S Y E : ℝ) (hn : 0 < n)
    (hS : μ^2 ≤ S) (hY : μ^2 - E ≤ Y) :
    k*μ - n/2*S - n*Y ≤ k^2/(6*n) + n*E := by
  have h := sq_nonneg (k-3*n*μ)
  have h₁ : k*μ - 3*n/2*μ^2 ≤ k^2/(6*n) := by
    rw [le_div_iff₀ (by positivity : (0:ℝ) < 6*n)]
    nlinarith only [h]
  nlinarith [mul_le_mul_of_nonneg_left hS hn.le, mul_le_mul_of_nonneg_left hY hn.le]

#print axioms convolutionStep
#print axioms penalty
end Mixed
