import Width
import Boxes
import Cancellation
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.FieldSimp

/-! From a separating set at each covered point and truncated orthogonality
of both laws to the directed probability bound of width.md. -/
namespace Assembly
open Finset
open scoped Classical
noncomputable section
variable {I X Y : Type} [DecidableEq I] [Fintype I] [Fintype X] [Fintype Y]


abbrev Low (I : Type) (d : ℕ) := {R : Finset I // R.card ≤ d}

def chars (d : ℕ) (x : X → I → ℝ) (R : Low I d) (a : X) :=
  Cancelling.chi (x a) R.val

def hat (d : ℕ) (B : Finset Y) (ν : Y → ℝ) (y : Y → I → ℝ)
    (R : Low I d) := Cancelling.coef B ν y R.val

def piece (d : ℕ) (x : X → I → ℝ) (h : Low I d → ℝ)
    (p : ℤ → ℝ) (j : ℕ) (J : Finset I) :=
  Fillings.synth (chars d x)
    (fun R => if J ∈ powersetCard j R.val
      then Cancelling.lag p j R.val.card * h R else 0)

omit [DecidableEq I] in
theorem estimate (d : ℕ) (B : Finset Y) (ν : Y → ℝ) (y : Y → I → ℝ)
    (pos : ∀ i, 0 ≤ ν i) (orth : Fillings.ortho ν (chars d y)) :
    ∑ R, hat d B ν y R ^ 2 ≤ ∑ b ∈ B, ν b := by
  let f (b : Y) : ℝ := if b ∈ B then 1 else 0
  have H := Fillings.bessel ν f (chars d y) pos orth
  have h (R : Low I d) :
      (∑ b, ν b * f b * chars d y R b) = hat d B ν y R := by
    simp only [f, hat, Cancelling.coef, chars, mul_ite, mul_one, mul_zero,
      ite_mul, zero_mul, ← sum_filter]
    simp
  simp_rw [h] at H
  refine H.trans_eq ?_
  simp [f, ite_pow, ← sum_filter]

omit [Fintype Y] in
theorem mean (d : ℕ) (B : Finset Y) (ν : Y → ℝ) (y : Y → I → ℝ)
    (μ : X → ℝ) (x : X → I → ℝ) (orth : Fillings.ortho μ (chars d x))
    (p : ℤ → ℝ) (hp : p 0 = 1) :
    (∑ a, μ a * piece d x (hat d B ν y) p 0 ∅ a) = ∑ b ∈ B, ν b := by
  let e : Low I d := ⟨∅, by simp⟩
  have he (a : X) : chars d x e a = 1 := by simp [chars, e, Cancelling.chi]
  unfold piece
  have h := Fillings.expand μ (chars d x e) (chars d x)
    (fun R => if (∅ : Finset I) ∈ powersetCard 0 R.val
      then Cancelling.lag p 0 R.val.card * hat d B ν y R else 0)
  simp_rw [orth e] at h
  simp only [he, mul_one, mul_ite, mul_zero, sum_ite_eq, mem_univ, if_true] at h
  refine h.trans ?_
  simp [e, Cancelling.lag, hp, hat, Cancelling.coef, Cancelling.chi]

theorem second (d : ℕ) (μ : X → ℝ) (x : X → I → ℝ)
    (orth : Fillings.ortho μ (chars d x)) (h : Low I d → ℝ)
    (p : ℤ → ℝ) (hp : ∀ r, |p r| ≤ 1) :
    (∑ a, μ a * piece d x h p 0 ∅ a ^ 2) ≤ ∑ R, h R ^ 2 := by
  unfold piece
  rw [Fillings.energy _ _ _ orth]
  refine sum_le_sum fun R _ => ?_
  simp only [mem_powersetCard, empty_subset, card_empty, and_self, if_true,
    Cancelling.lag, mul_pow]
  exact mul_le_of_le_one_left (sq_nonneg _) ((sq_le_one_iff_abs_le_one _).mpr (hp _))

theorem energy (d j : ℕ) (μ : X → ℝ) (x : X → I → ℝ)
    (orth : Fillings.ortho μ (chars d x)) (h : Low I d → ℝ)
    (p : ℤ → ℝ) (u : ℝ) (hu : ∀ r, |Cancelling.lag p j r| ≤ u) :
    (∑ J, ∑ a, μ a * piece d x h p j J a ^ 2) ≤
    (d.choose j:ℝ) * u ^ 2 * ∑ R, h R ^ 2 := by
  unfold piece
  simp_rw [Fillings.energy _ _ _ orth]
  rw [sum_comm, mul_sum]
  refine sum_le_sum fun R _ => ?_
  simp only [ite_pow, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true,
    zero_pow, ← sum_filter, filter_mem_eq_inter, univ_inter, sum_const,
    card_powersetCard, nsmul_eq_mul, mul_pow, ← mul_assoc]
  refine mul_le_mul_of_nonneg_right ?_ (sq_nonneg _)
  exact mul_le_mul (Nat.cast_le.mpr (Nat.choose_le_choose j R.property))
    (sq_le_sq.mpr ((hu _).trans (le_abs_self _))) (sq_nonneg _) (by positivity)


omit [Fintype Y] [Fintype X] in
theorem byTerm (d s : ℕ) (B : Finset Y) (ν : Y → ℝ) (y : Y → I → ℝ)
    (x : X → I → ℝ) (a : X) (p : ℤ → ℝ)
    (hp : ∀ j ≤ s, ∀ r : ℕ, d < r → Cancelling.lag p j r = 0)
    (T J : Finset I) (hT : T.card ≤ s) (hJ : J ∈ T.powerset) :
    piece d x (hat d B ν y) p J.card J a =
    ∑ R ∈ (univ : Finset I).powerset,
       (if J ⊆ R then Cancelling.lag p J.card R.card else 0) *
         Cancelling.chi (x a) R * Cancelling.coef B ν y R := by
  let f (R : Finset I) := (if J ⊆ R then Cancelling.lag p J.card R.card else 0) *
    Cancelling.chi (x a) R * Cancelling.coef B ν y R
  have hj := (card_le_card (mem_powerset.mp hJ)).trans hT
  have q : ∑ R : {R : Finset I // ¬ R.card ≤ d}, f R.val = 0 := by
    refine sum_eq_zero fun R _ => ?_
    simp [f, hp J.card hj R.val.card (lt_of_not_ge R.property)]
  rw [powerset_univ]
  change _ = ∑ R, f R
  rw [← Fintype.sum_subtype_add_sum_subtype (fun R : Finset I => R.card ≤ d) f, q, add_zero]
  unfold piece Fillings.synth
  refine sum_congr rfl fun R _ => ?_
  simp only [mem_powersetCard, and_true, f, chars, hat]
  split <;> ring

omit [Fintype Y] [Fintype X] in
theorem grouped (d s : ℕ) (B : Finset Y) (ν : Y → ℝ) (y : Y → I → ℝ)
    (x : X → I → ℝ) (a : X) (p : ℤ → ℝ)
    (hp : ∀ j ≤ s, ∀ r : ℕ, d < r → Cancelling.lag p j r = 0)
    (T : Finset I) (hT : T.card ≤ s)
    (diff : ∀ b ∈ B, ∃ i ∈ T, x a i * y b i = -1) :
    piece d x (hat d B ν y) p 0 ∅ a =
    -∑ j ∈ range s, ∑ J ∈ powersetCard (j+1) T,
      piece d x (hat d B ν y) p (j+1) J a := by
  let W := piece d x (hat d B ν y) p
  have sep : ∀ b ∈ B, ∃ i ∈ (univ : Finset I), i ∈ T ∧ x a i * y b i = -1 := by
    intro b hb
    obtain ⟨i,hi,h⟩ := diff b hb
    exact ⟨i,mem_univ _,hi,h⟩
  have van : (∑ J ∈ T.powerset, W J.card J a) = 0 := by
    rw [sum_congr rfl (byTerm d s B ν y x a p hp T · hT ·)]
    rw [sum_comm]
    simp_rw [← sum_mul, Cancelling.outside]
    exact Cancelling.cancel _ _ _ _ _ _ _ sep
  have covers (J : Finset I) (h : J ∈ T.powerset) : J.card ∈ range (s+1) :=
    mem_range.mpr (Nat.lt_succ_of_le ((card_le_card (mem_powerset.mp h)).trans hT))
  rw [← sum_fiberwise_of_maps_to (g := Finset.card) covers, sum_range_succ'] at van
  apply eq_neg_of_add_eq_zero_left
  rw [add_comm]
  have id (j : ℕ) : (∑ J ∈ T.powerset.filter (fun J => J.card = j), W J.card J a) =
      ∑ J ∈ powersetCard j T, W j J a := by
    refine sum_congr ?_ fun J h => ?_
    · ext J
      simp [mem_powersetCard]
    · rw [(mem_powersetCard.mp h).2]
  simp_rw [id] at van
  simpa [W] using van


theorem scaling (s d j : ℕ) (C : ℝ) :
    (s.choose j:ℝ) * ((d.choose j:ℝ) * (j.factorial * C ^ j) ^ 2) ≤
      ((C * Real.sqrt (s*d)) ^ j) ^ 2 := by
  have hs := Nat.choose_le_pow_div (α := ℝ) j s
  have hd := Nat.choose_le_pow_div (α := ℝ) j d
  have h : (0:ℝ) < j.factorial := by exact_mod_cast j.factorial_pos
  refine (mul_le_mul hs (mul_le_mul_of_nonneg_right hd (sq_nonneg _))
    (by positivity) (by positivity)).trans ?_
  rw [← pow_mul, Nat.mul_comm j, pow_mul, mul_pow C (Real.sqrt _) 2, Real.sq_sqrt (by positivity)]
  rw [mul_pow (C^2) _ j, mul_pow (s:ℝ) d j]
  have fac : (j.factorial:ℝ)⁻¹ * (j.factorial:ℝ) = 1 := inv_mul_cancel₀ h.ne'
  apply le_of_eq
  calc
    _ = ((j.factorial:ℝ)⁻¹ * (j.factorial:ℝ)) ^ 2 *
        ((C^2)^j * ((s:ℝ)^j * (d:ℝ)^j)) := by ring
    _ = _ := by rw [fac, one_pow, one_mul]

theorem order (d s j : ℕ) (μ : X → ℝ) (x : X → I → ℝ)
    (pos : ∀ a, 0 ≤ μ a) (norm : ∑ a, μ a = 1)
    (orth : Fillings.ortho μ (chars d x)) (h : Low I d → ℝ)
    (hsq : ∑ R, h R ^ 2 ≤ 1)
    (T : X → Finset I) (hT : ∀ a, (T a).card ≤ s)
    (p : ℤ → ℝ) (C : ℝ) (hC : 0 ≤ C)
    (hu : ∀ r, |Cancelling.lag p j r| ≤ j.factorial * C ^ j) :
    (∑ a, μ a * |∑ J ∈ powersetCard j (T a), piece d x h p j J a|) ≤
    (C * Real.sqrt (s*d)) ^ j := by
  apply Fillings.selected μ (piece d x h p j) (fun a => powersetCard j (T a))
    (s.choose j) _ pos norm
  · intro a
    rw [card_powersetCard]
    exact Nat.choose_le_choose j (hT a)
  · positivity
  refine le_trans ?_ (scaling s d j C)
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  refine (energy d j μ x orth h p _ hu).trans ?_
  exact mul_le_of_le_one_right (by positivity) hsq

theorem directed (d s : ℕ) (B : Finset Y) (ν : Y → ℝ) (y : Y → I → ℝ)
    (A : Finset X) (μ : X → ℝ) (x : X → I → ℝ)
    (pos : ∀ a, 0 ≤ μ a) (norm : ∑ a, μ a = 1)
    (pos' : ∀ b, 0 ≤ ν b) (norm' : ∑ b, ν b = 1)
    (orth : Fillings.ortho μ (chars d x)) (orth' : Fillings.ortho ν (chars d y))
    (T : X → Finset I) (hT : ∀ a, (T a).card ≤ s)
    (diff : ∀ a ∈ A, ∀ b ∈ B, ∃ i ∈ T a, x a i * y b i = -1)
    (p : ℤ → ℝ) (C : ℝ) (hC : 0 ≤ C)
    (p0 : p 0 = 1) (pu : ∀ r, |p r| ≤ 1)
    (hp : ∀ j ≤ s, ∀ r : ℕ, d < r → Cancelling.lag p j r = 0)
    (hu : ∀ j ≤ s, ∀ r, |Cancelling.lag p j r| ≤ j.factorial * C ^ j) :
    (∑ a ∈ A, μ a) ≤ 1 - (∑ b ∈ B, ν b) +
      2 * ∑ j ∈ range s, (C * Real.sqrt (s*d)) ^ (j+1) := by
  let h := hat d B ν y
  let Z (j : ℕ) (a : X) := ∑ J ∈ powersetCard j (T a), piece d x h p j J a
  have e := estimate d B ν y pos' orth'
  have e' : ∑ R, h R ^ 2 ≤ 1 :=
    e.trans ((sum_le_sum_of_subset_of_nonneg (subset_univ B)
      (fun b _ _ => pos' b)).trans_eq norm')
  apply Fillings.transfer μ (piece d x h p 0 ∅) A _ _ pos norm
    (mean d B ν y μ x orth p p0) ((second d μ x orth h p pu).trans e)
  calc
    _ ≤ ∑ a ∈ A, μ a * ∑ j ∈ range s, |Z (j+1) a| := by
      refine sum_le_sum fun a ha => mul_le_mul_of_nonneg_left ?_ (pos a)
      unfold h
      rw [grouped d s B ν y x a p hp (T a) (hT a) (diff a ha), abs_neg]
      exact abs_sum_le_sum_abs _ _
    _ ≤ ∑ a, μ a * ∑ j ∈ range s, |Z (j+1) a| :=
      sum_le_sum_of_subset_of_nonneg (subset_univ A) fun a _ _ =>
        mul_nonneg (pos a) (sum_nonneg fun _ _ => abs_nonneg _)
    _ ≤ _ := by
      simp_rw [mul_sum]
      rw [sum_comm]
      refine sum_le_sum fun j hj => ?_
      exact order d s (j+1) μ x pos norm orth h e' T hT p C hC
        (hu _ (mem_range.mp hj))


theorem same (p : ℤ → ℝ) (j : ℕ) :
    Cancelling.lag p j = Boxes.lag p j := by
  induction j with
  | zero => rfl
  | succ j ih => rw [Cancelling.lag, Boxes.lag, ih]

theorem size_sum (N : ℕ → ℕ) (a s : ℕ) :
    (Boxes.size N a s:ℝ) = ∑ i ∈ range s, (N (a+i):ℝ) := by
  induction s generalizing a with
  | zero => simp [Boxes.size]
  | succ s ih =>
    rw [Boxes.size, Nat.cast_add, ih, sum_range_succ', add_zero, add_comm]
    congr 1
    exact sum_congr rfl fun i _ => by rw [show a+1+i = a+(i+1) by omega]


def H (s : ℕ) : ℝ := ∑ i ∈ range s, 1/((i:ℝ)+1)
def padding (d s : ℕ) (i : ℕ) : ℝ := ((d:ℝ)-s) / (H s * ((i:ℝ)+1))
def lengths (d s : ℕ) (i : ℕ) : ℕ := ⌈padding d s i⌉₊ - 1

theorem Hpos (s : ℕ) (hs : 0 < s) : 0 < H s :=
  sum_pos (fun _ _ => by positivity) ⟨0,mem_range.mpr hs⟩

theorem parameters (s d : ℕ) (hs : 0 < s) (hd : s < d) :
    Boxes.size (lengths d s) 0 s ≤ d-s ∧
    ∀ i < s, 2/((lengths d s i:ℝ)+1) ≤ ((i:ℝ)+1) * (2*H s / ((d:ℝ)-s)) := by
  have hH := Hpos s hs
  have hr : 0 < (d:ℝ)-s := sub_pos.mpr (Nat.cast_lt.mpr hd)
  have pos (i : ℕ) : 0 < padding d s i := by unfold padding; positivity
  have eq (i : ℕ) : (lengths d s i:ℝ) + 1 = (⌈padding d s i⌉₊:ℝ) := by
    have h : 1 ≤ ⌈padding d s i⌉₊ := Nat.ceil_pos.mpr (pos i)
    rw [lengths, Nat.cast_sub h, Nat.cast_one, sub_add_cancel]
  constructor
  · apply (Nat.cast_le (α := ℝ)).mp
    rw [size_sum, Nat.cast_sub hd.le]
    calc
      _ ≤ ∑ i ∈ range s, ((d:ℝ)-s) / H s * (1/((i:ℝ)+1)) := by
        refine sum_le_sum fun i _ => ?_
        rw [zero_add, show ((d:ℝ)-s) / H s * (1/((i:ℝ)+1)) = padding d s i by
            rw [padding, div_mul_div_comm, mul_one]]
        linarith only [eq i, Nat.ceil_lt_add_one (pos i).le]
      _ = _ := by
        rw [← mul_sum]
        exact div_mul_cancel₀ _ hH.ne'
  intro i _
  have hl : padding d s i ≤ (lengths d s i:ℝ)+1 := by rw [eq]; apply Nat.le_ceil
  calc
    _ ≤ 2 / padding d s i := div_le_div_of_nonneg_left (by norm_num) (pos i) hl
    _ = _ := by rw [padding, div_div_eq_mul_div]; ring


theorem probability (d s : ℕ) (hs : 0 < s) (hd : s < d)
    (B : Finset Y) (ν : Y → ℝ) (y : Y → I → ℝ)
    (A : Finset X) (μ : X → ℝ) (x : X → I → ℝ)
    (pos : ∀ a, 0 ≤ μ a) (norm : ∑ a, μ a = 1)
    (pos' : ∀ b, 0 ≤ ν b) (norm' : ∑ b, ν b = 1)
    (orth : Fillings.ortho μ (chars d x)) (orth' : Fillings.ortho ν (chars d y))
    (T : X → Finset I) (hT : ∀ a, (T a).card ≤ s)
    (diff : ∀ a ∈ A, ∀ b ∈ B, ∃ i ∈ T a, x a i * y b i = -1) :
    (∑ a ∈ A, μ a) ≤ 1 - (∑ b ∈ B, ν b) +
      2 * ∑ j ∈ range s,
        (2 * H s / ((d:ℝ)-s) * Real.sqrt (s*d)) ^ (j+1) := by
  have hH := Hpos s hs
  have hr : 0 < (d:ℝ)-s := sub_pos.mpr (Nat.cast_lt.mpr hd)
  have hC : 0 ≤ 2*H s / ((d:ℝ)-s) := by positivity
  obtain ⟨short, bound⟩ := parameters s d hs hd
  refine directed d s B ν y A μ x pos norm pos' norm' orth orth' T hT diff
    (Boxes.smooth (lengths d s) 0 s) _ hC (Boxes.left _ _ _ _ le_rfl) ?_ ?_ ?_
  · intro r
    have pair := Boxes.unit (lengths d s) 0 s r
    rw [abs_of_nonneg pair.1]
    exact pair.2
  · intro j hj r hh
    rw [same]
    exact Boxes.support _ _ _ _ _ (by omega)
  · intro j hj r
    rw [same]
    exact (Boxes.sup _ _ _ _ hj _).trans (Boxes.scaled _ _ hC s j hj bound)



omit [Fintype I] in
theorem product (x : I → ℝ) (sign : ∀ i, x i * x i = 1) (R S : Finset I) :
    Cancelling.chi x R * Cancelling.chi x S = Cancelling.chi x ((R \ S) ∪ (S \ R)) := by
  unfold Cancelling.chi
  have h : (∏ i ∈ R ∩ S, x i) * (∏ i ∈ R ∩ S, x i) = 1 := by
    rw [← prod_mul_distrib]
    simp [sign]
  have eq (T U : Finset I) : T \ (T ∩ U) = T \ U := by ext i; simp
  have q := prod_sdiff (f := x) (inter_subset_left : R ∩ S ⊆ R)
  have v := prod_sdiff (f := x) (inter_subset_left : S ∩ R ⊆ S)
  rw [eq] at q
  rw [eq, inter_comm S R] at v
  rw [← q, ← v, prod_union disjoint_sdiff_sdiff, mul_mul_mul_comm, h, mul_one]

theorem orthogonal (d : ℕ) (x : X → I → ℝ) (μ : X → ℝ)
    (norm : ∑ a, μ a = 1) (sign : ∀ a i, x a i * x a i = 1)
    (low : ∀ R : Finset I, R ≠ ∅ → R.card ≤ 2*d →
      (∑ a, μ a * Cancelling.chi (x a) R) = 0) :
    Fillings.ortho μ (chars d x) := by
  intro R S
  simp_rw [mul_assoc, chars, product _ (sign _)]
  split
  · next h => simpa [h, Cancelling.chi] using norm
  · next h =>
    refine low _ ?_ ?_
    · intro e
      have q := Finset.union_eq_empty.mp e
      exact h (Subtype.ext (Subset.antisymm (sdiff_eq_empty_iff_subset.mp q.1)
        (sdiff_eq_empty_iff_subset.mp q.2)))
    · rw [two_mul]
      exact (card_union_le _ _).trans (Nat.add_le_add
        ((card_le_card sdiff_subset).trans R.property)
        ((card_le_card sdiff_subset).trans S.property))

/-- Two probability measures on words and a separating certificate for every
positive word. The size, location and contents of that set may vary by word. -/
theorem discrepancy (d s : ℕ) (hs : 0 < s) (hd : s < d)
    (A : Finset X) (x : X → I → ℝ) (sign : ∀ a i, x a i * x a i = 1)
    (μ ν : X → ℝ) (pos : ∀ a, 0 ≤ μ a) (norm : ∑ a, μ a = 1)
    (pos' : ∀ b, 0 ≤ ν b) (norm' : ∑ b, ν b = 1)
    (low : ∀ R : Finset I, R ≠ ∅ → R.card ≤ 2*d →
      (∑ a, μ a * Cancelling.chi (x a) R) = 0)
    (low' : ∀ R : Finset I, R ≠ ∅ → R.card ≤ 2*d →
      (∑ a, ν a * Cancelling.chi (x a) R) = 0)
    (T : X → Finset I) (hT : ∀ a, (T a).card ≤ s)
    (diff : ∀ a ∈ A, ∀ b ∉ A, ∃ i ∈ T a, x a i * x b i = -1) :
    |(∑ a ∈ A, μ a) - ∑ a ∈ A, ν a| ≤
      2 * ∑ j ∈ range s,
        (2 * H s / ((d:ℝ)-s) * Real.sqrt (s*d)) ^ (j+1) := by
  have o := orthogonal d x μ norm sign low
  have o' := orthogonal d x ν norm' sign low'
  have z : ∀ a ∈ A, ∀ b ∈ Aᶜ, ∃ i ∈ T a, x a i * x b i = -1 :=
    fun a ha b hb => diff a ha b (mem_compl.mp hb)
  rw [abs_le]
  constructor
  · linarith only [probability d s hs hd _ μ x _ ν x pos' norm' pos norm o' o T hT z,
        (sum_add_sum_compl A μ).trans norm]
  · linarith only [probability d s hs hd _ ν x _ μ x pos norm pos' norm' o o' T hT z,
        (sum_add_sum_compl A ν).trans norm']

theorem small_error (s : ℕ) (ρ : ℝ) (pos : 0 ≤ ρ) (h : ρ ≤ 1/100) :
    2 * (∑ j ∈ range s, ρ ^ (j+1)) ≤ 1/48 := by
  suffices (∑ j ∈ range s, ρ ^ (j+1)) ≤ 1/99 by linarith
  induction s with
  | zero => simp
  | succ s ih =>
    rw [sum_range_succ']
    simp_rw [pow_succ ρ (_+1), ← sum_mul]
    linarith only [mul_le_mul_of_nonneg_right ih pos, h]

#print axioms grouped
#print axioms order
#print axioms directed
#print axioms parameters
#print axioms probability
#print axioms orthogonal
#print axioms discrepancy
#print axioms small_error
end
end Assembly
