import Mathlib.Data.Finset.Powerset
import SlqFixed
import SlqTables
import SlqAddress
import SlqBudget

/- Supervisor audit of the composition of three pinned proofs.
   See 2026-12-31-195917-hour-03.md for module names and revisions.
   The simultaneous bases on the local word supports remain hypotheses. -/
namespace SlqAssembly
open Finset SignedAddress AddressBudget

noncomputable section

/-- It is enough to check a single nonzero bit at a time against matrix
    units and output coordinates. The response factors do not depend on
    the query. Only the integer coefficient has a size constraint. -/
structure Digit (t R J N M : ℕ) where
  w : Fin N → Fin R → Fin t → ℤ
  D : Fin N → Fin R → Fin J → ℝ
  v : Fin N → Fin J → ℝ
  small : ∀ l i b, |w l i b| ≤ ((2^M : ℕ) : ℤ)
  unit : ∀ i b k j e, (∑ l, (w l i b : ℝ) * D l k j * v l e) =
    if i = k then if j = e then (2 : ℝ)^b.val else 0 else 0

theorem signedBits (t : ℕ) (a : ℤ) : ∃ x : Fin t → ℤ,
    (∀ b, |x b| ≤ 1) ∧ (|a| ≤ ((2^t-1 : ℕ) : ℤ) →
      ∑ b, (x b : ℝ) * 2^b.val = (a : ℝ)) := by
  by_cases h : |a| ≤ ((2^t-1 : ℕ) : ℤ)
  · have hp := Nat.pow_pos (n := t) (by decide : 0 < 2)
    rw [abs_le] at h
    obtain ⟨b, hb, he⟩ := SharedDigits.radix 2 (by decide) t a.natAbs (by omega)
    have hc : (∑ k, (b k : ℝ) * 2^k.val) = (a.natAbs : ℝ) := by exact_mod_cast he
    by_cases ha : 0 ≤ a
    · refine ⟨fun i => (b i : ℤ), fun i => ?_, fun _ => ?_⟩
      · have := hb i
        simp only [abs_le]
        omega
      · simp only [Int.cast_natCast, hc]
        simpa only [Int.cast_natCast] using congrArg (fun z : ℤ => (z : ℝ))
          (show (a.natAbs : ℤ) = a by omega)
    · refine ⟨fun i => -(b i : ℤ), fun i => ?_, fun _ => ?_⟩
      · have := hb i
        simp only [abs_le]
        omega
      · simp only [Int.cast_neg, Int.cast_natCast, neg_mul, sum_neg_distrib, hc]
        simpa only [Int.cast_neg, Int.cast_natCast] using congrArg (fun z : ℤ => (z : ℝ))
          (show -(a.natAbs : ℤ) = a by omega)
  · exact ⟨fun _ => 0, by simp, fun he => (h he).elim⟩

theorem makeStage {t R J N M f : ℕ} (A : Digit t R J N M)
    (h : t*R*2^M < 2^f) :
    Nonempty (Stage (Fin R) (Fin J) (Fin N) (2^t-1) (2^f-1)) := by
  choose x hx ex using signedBits t
  let y (a : Fin R → ℤ) l := ∑ i, ∑ b, x (a i) b * A.w l i b
  refine ⟨⟨y, A.D, A.v, ?_, ?_⟩⟩
  · intro a _ l
    calc
      |y a l| ≤ ∑ i : Fin R, ∑ _ : Fin t, ((2^M : ℕ) : ℤ) := by
        refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
        refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun b _ => ?_)
        rw [abs_mul]
        exact (mul_le_of_le_one_left (abs_nonneg _) (hx _ _)).trans (A.small _ _ _)
      _ = ((t*R*2^M : ℕ) : ℤ) := by simp; ring
      _ ≤ _ := Int.ofNat_le.mpr (by omega)
  · intro a ha k j e
    calc
      _ = ∑ i, ∑ b, (x (a i) b : ℝ) * (∑ l, (A.w l i b : ℝ)*A.D l k j*A.v l e) := by
        simp only [y, Int.cast_sum, Int.cast_mul, sum_mul, mul_sum, mul_assoc]
        rw [sum_comm]
        exact sum_congr rfl fun _ _ => sum_comm
      _ = _ := by
        simp_rw [A.unit]
        by_cases he : j = e
        · simp [he, ex _ (ha k)]
        · simp [he]

#print axioms makeStage


/-- This is the only local input required from the fixed-count tensor
    construction with common binary bases. The lower digit bound is
    supplied by the schedule below. -/
def Layers : Prop :=
  ∀ t : ℕ, 65536 ≤ t → ∀ d : ℕ, 2*t ≤ 2^d → 2^d ≤ 4*t →
    let m := t / 64
    Nonempty (Digit t (rows m d) (cols m d) (paths m d) (m+2*d))

def Built (t f R J N : ℕ) : Prop :=
  ∃ (I C L : Type) (_ : Fintype I) (_ : Fintype C) (_ : Fintype L) (_ : DecidableEq C),
    Fintype.card I = R ∧ Fintype.card C = J ∧ Fintype.card L = N ∧
      Nonempty (Stage I C L (2^t-1) (2^f-1))

def identityStage (t : ℕ) : Stage Unit Unit Unit (2^t-1) (2^t-1) where
  addr a _ := a ()
  D _ _ _ := 1
  v _ _ := 1
  bound a ha _ := ha ()
  correct a _ i j e := by cases i; cases j; cases e; simp

theorem join {t c f R J N R' J' N' : ℕ} (a : Built t c R J N) (b : Built c f R' J' N') :
    Built t f (R*R') (J*J') (N*N') := by
  obtain ⟨I, C, L, _, _, _, _, hr, hj, hn, ⟨S⟩⟩ := a
  obtain ⟨I', C', L', _, _, _, _, hr', hj', hn', ⟨T⟩⟩ := b
  exact ⟨I × I', C × C', L × L', inferInstance, inferInstance, inferInstance,
    inferInstance, by simp [hr, hr'], by simp [hj, hj'], by simp [hn, hn'], ⟨nest S T⟩⟩

theorem tower (cert : Layers) (t : ℕ) :
    ∃ f R J N, Run t f R J N ∧ 0 < R ∧ 0 < J ∧ f < 65536 ∧ Built t f R J N := by
  induction t using Nat.strong_induction_on with
  | h t ih =>
    by_cases stop : t < 65536
    · exact ⟨t, 1, 1, 1, Run.done stop, Nat.one_pos, Nat.one_pos, stop,
        Unit, Unit, Unit, inferInstance, inferInstance, inferInstance, inferInstance,
        by simp, by simp, by simp, ⟨identityStage t⟩⟩
    have active : 65536 ≤ t := by omega
    let k := Nat.log 2 t
    let d := Nat.clog 2 (2*t)
    have hk : 16 ≤ k := Nat.le_log_of_pow_le (by decide) (by omega)
    have lo : 2^k ≤ t := Nat.pow_log_le_self 2 (by omega)
    have hi : t < 2^(k+1) := Nat.lt_pow_succ_log_self (by decide) _
    have digit : 2*t ≤ 2^d := Nat.le_pow_clog (by decide) _
    have top : 2^d ≤ 4*t := by
      have h := Nat.pow_pred_clog_lt_self (by decide : 1 < 2) (show 1 < 2*t by omega)
      change 2^(d-1) < 2*t at h
      have hd : 0 < d := Nat.clog_pos (by decide) (by omega)
      have he : 2^d = 2^(d-1)*2 := by rw [← pow_succ, Nat.sub_add_cancel (by omega)]
      omega
    have hd : d ≤ k+2 := by
      apply (Nat.le_pow_iff_clog_le (by decide : 1 < 2)).mp
      rw [pow_succ]
      omega
    have hr := reserve hk
    have hR : 0 < rows (t/64) d := by
      have hh := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : k+1 ≤ t/64)
      unfold rows spare
      omega
    have hJ : 0 < cols (t/64) d :=
      Nat.mul_pos (Nat.choose_pos (by omega)) (Nat.pow_pos (by decide))
    obtain ⟨A⟩ := cert t active d digit top
    have stage : Built t (t/2) (rows (t/64) d) (cols (t/64) d) (paths (t/64) d) :=
      ⟨Fin _, Fin _, Fin _, inferInstance, inferInstance, inferInstance, inferInstance,
        Fintype.card_fin _, Fintype.card_fin _, Fintype.card_fin _,
        makeStage A (sizeStep hk lo hi hd).1⟩
    obtain ⟨f, R, J, N, run, rp, jp, hf, sub⟩ := ih (t/2) (by omega)
    exact ⟨_, _, _, _, Run.step active top run, Nat.mul_pos hR rp, Nat.mul_pos hJ jp, hf,
      join stage sub⟩

#print axioms tower


theorem floorBounds (x a : ℕ) (ha : 0 < a) :
    a * (x/a) ≤ x ∧ x < a * (x/a+1) := by
  have he := Nat.mod_add_div x a
  have ht := Nat.mod_lt x ha
  rw [Nat.mul_add, Nat.mul_one]
  omega

theorem cover (u a : ℕ) (hu : 0 < u) (ha : 0 < a) :
    ∃ P : ℕ, u ≤ P*a ∧ P*a ≤ u+a := by
  obtain ⟨lo, hi⟩ := floorBounds (u-1) a ha
  refine ⟨(u-1)/a+1, ?_⟩
  rw [Nat.mul_comm, Nat.mul_add, Nat.mul_one]
  rw [Nat.mul_add, Nat.mul_one] at hi
  omega

/-- The dictionary in this statement is the one whose cost is charged.
    No schedule, embedding, recursion depth or rounding choices are assumed. -/
theorem simultaneous (cert : Layers) (u : ℕ) (hu : 0 < u)
    (big : 1048576 < Nat.log 2 u) :
    ∃ s storage : ℕ, Nat.log 2 u * s ≤ 1048576*u^2 ∧ s < u^2 ∧
      storage ≤ u^3 ∧ ListScheme u s storage := by
  let t := Nat.clog 2 (u^4)
  obtain ⟨f, R, J, N, run, hR, hJ, hf, h⟩ := tower cert t
  let g := Nat.log 2 u / (f+1)
  obtain ⟨fit, maximal⟩ := floorBounds (Nat.log 2 u) (f+1) (by omega)
  change Nat.log 2 u < (f+1)*(g+1) at maximal
  have hg : 0 < g := by
    by_contra hg
    rw [Nat.eq_zero_of_not_pos hg, zero_add, mul_one] at maximal
    omega
  obtain ⟨P, hp, hp'⟩ := cover u (g*R) hu (Nat.mul_pos hg hR)
  obtain ⟨Q, hq, hq'⟩ := cover u J hu hJ
  obtain ⟨_, cost, strict, space⟩ := AddressBudget.cap hu big run fit maximal hp' hq'
  obtain ⟨I, C, L, _, _, _, _, hr, hj, hn, ⟨S⟩⟩ := h
  have ha : u^4 ≤ (2^t-1)+1 := by
    have : u^4 ≤ 2^t := Nat.le_pow_clog (by decide) _
    omega
  have scheme := SignedAddress.bundle (P := P) (Q := Q) (g := g) hu ha
    (by rw [hr, Nat.mul_comm R g]; exact hp) (by rw [hj]; exact hq) S
  have alphabet : 2*(2^f-1)+1 = 2^(f+1)-1 := by
    have := Nat.pow_pos (n := f) (by decide : 0 < 2)
    rw [pow_succ]
    omega
  rw [hn, alphabet] at scheme
  exact ⟨_, _, cost, strict, space, scheme⟩

#print axioms simultaneous


/- Connect the local certificate to the actual pruned tensor, rather than
   assuming a decoding identity. The rows U and columns V of the inverse
   maps below concern only the separate bases selected in each support. -/
namespace Words
open FixedCounts

def kept (M m : ℕ) : Finset (Fin M → Fin 5) :=
  univ.filter (fun l => m ≤ (univ.filter (fun i => l i ≠ 4)).card)


def support {M : ℕ} (l : Fin M → Fin 5) := univ.filter (fun i => l i ≠ 4)

theorem countKept (m d : ℕ) : (kept (m+2*d) m).card = paths m d := by
  let M := m+2*d
  let offset (l : Fin M → Fin 5) := (support l).card - m
  have bounds (l : Fin M → Fin 5) (hl : l ∈ kept M m) :
      m ≤ (support l).card ∧ (support l).card ≤ m+2*d :=
    ⟨(mem_filter.mp hl).2, by simpa [M] using card_le_univ (support l)⟩
  have outer : Set.MapsTo offset ↑(kept M m) ↑(range (2*d+1)) := by
    intro l hl
    obtain ⟨_, hu⟩ := bounds l hl
    exact mem_range.mpr (by unfold offset; omega)
  rw [card_eq_sum_card_fiberwise outer, paths]
  refine sum_congr rfl fun i _ => ?_
  let group := (kept M m).filter (fun l => offset l = i)
  have inner : Set.MapsTo (@support M) ↑group ↑(powersetCard (m+i) (univ : Finset (Fin M))) := by
    intro l hl
    obtain ⟨ha, hb⟩ := mem_filter.mp hl
    obtain ⟨lo, _⟩ := bounds l ha
    unfold offset at hb
    exact mem_powersetCard.mpr ⟨subset_univ _, by omega⟩
  rw [card_eq_sum_card_fiberwise inner]
  have fiber (s : Finset (Fin M)) (hs : s.card = m+i) :
      (group.filter (fun l => support l = s)).card = 4^(m+i) := by
    let choices (x : Fin M) := if x ∈ s then (univ.erase (4 : Fin 5)) else {4}
    have he : group.filter (fun l => support l = s) = Fintype.piFinset choices := by
      ext l
      rw [mem_filter, Fintype.mem_piFinset]
      constructor
      · rintro ⟨_, hl⟩ x
        have iff : x ∈ s ↔ l x ≠ 4 := by rw [← hl]; simp [support]
        by_cases hx : x ∈ s
        · simp [choices, hx, iff.mp hx]
        · simp [choices, hx, show l x = 4 by by_contra hn; exact hx (iff.mpr hn)]
      · intro hv
        have he : support l = s := by
          ext x
          have hh := hv x
          by_cases hx : x ∈ s
          · simp [choices, hx] at hh
            simp [support, hx, hh]
          · simp [choices, hx] at hh
            simp [support, hx, hh]
        refine ⟨mem_filter.mpr ⟨?_, ?_⟩, he⟩
        · exact mem_filter.mpr ⟨mem_univ _, show m ≤ (support l).card by rw [he, hs]; omega⟩
        · simp [offset, he, hs]
    have sz (x : Fin M) : (choices x).card = if x ∈ s then 4 else 1 := by
      by_cases hx : x ∈ s <;> simp [choices, hx, card_erase_of_mem]
    rw [he, Fintype.card_piFinset]
    simp_rw [sz]
    rw [← prod_filter, prod_const]
    simp [hs]
  calc
    _ = ∑ _s ∈ powersetCard (m+i) (univ : Finset (Fin M)), 4^(m+i) :=
      sum_congr rfl fun s hs => fiber s (mem_powersetCard.mp hs).2
    _ = _ := by simp [card_powersetCard, M, layer]

#print axioms countKept

structure Supports (M m d R J t : ℕ) where
  A : Fin J → Fin R → Fin M → Fin 5
  B : Fin J → Fin t → Fin M → Fin 4
  matchCol : ∀ j e r k, (∀ i, colA (A j r i) = rowB (B e k i)) ↔ j = e
  colWeight : ∀ j r, (∑ i, mark (colA (A j r i)) 1) = (2*d : ℤ)
  rowWeight : ∀ e k, (∑ i, mark (rowB (B e k i)) 1) = (2*d : ℤ)
  digitWeight : ∀ e k, (∑ i, mark (colB (B e k i)) 2) = (d : ℤ)
  free : ∀ j r, (univ.filter (fun i => colA (A j r i) ≠ 1)).card = m
  p : (Fin M → ℕ) → Fin R → ℤ
  q : (Fin M → ℕ) → Fin t → ℤ
  bp : ∀ w h, |p w h| ≤ 1
  bq : ∀ w b, |q w b| ≤ 1
  U : Fin J → Fin R → Fin R → ℝ
  V : Fin J → Fin t → ℝ
  left : ∀ j i h, (∑ r, U j i r * (p (rowA ∘ A j r) h : ℝ)) = if h = i then 1 else 0
  right : ∀ e b, (∑ k, V e k * (q (colB ∘ B e k) b : ℝ)) = (2 : ℝ)^b.val

structure Bases (M m d R J t N : ℕ) extends Supports M m d R J t where
  count : (kept M m).card = N

variable {M m d R J t N : ℕ} (F : Bases M m d R J t N)

def term : Fin N ≃ ↥(kept M m) :=
  (Fintype.equivFinOfCardEq ((Fintype.card_coe (kept M m)).trans F.count)).symm

def X (l : Fin M → Fin 5) (j : Fin J) (r : Fin R) := ∏ i, x (l i) (F.A j r i)
def Y (l : Fin M → Fin 5) (e : Fin J) (k : Fin t) := ∏ i, y (l i) (F.B e k i)
def Z (l : Fin M → Fin 5) (c : Fin M → Fin 4) := ∏ i, z (l i) (c i)

def value (c : Fin M → Fin 4) (h : Fin R) (b : Fin t) :=
  if (∑ i, mark (rowC (c i)) 2) = (d : ℤ) then
    F.p (colC ∘ c) h * F.q (rowC ∘ c) b else 0

def weight (l : Fin M → Fin 5) (h : Fin R) (b : Fin t) :=
  ∑ c, Z l c * value F c h b

theorem small (l : Fin M → Fin 5) (h : Fin R) (b : Fin t) :
    |weight F l h b| ≤ ((2^M : ℕ) : ℤ) := by
  rw [Nat.cast_pow, Nat.cast_ofNat]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum ?_).trans (mass l))
  intro c _
  rw [abs_mul]
  apply mul_le_of_le_one_right (abs_nonneg _)
  unfold value
  split
  · rw [abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg _) (F.bq _ _)).trans (F.bp _ _)
  · decide

def traceWord (a : Fin M → Fin 5) (b c : Fin M → Fin 4) :=
  ∏ i, traceCoeff (a i) (b i) (c i)

theorem sumTrace (j e : Fin J) (r : Fin R) (k : Fin t) :
    (∑ c, traceWord (F.A j r) (F.B e k) c) = if j = e then 1 else 0 := by
  have one : ∀ (a : Fin 5) (b : Fin 4),
      (∑ c, traceCoeff a b c) = if colA a = rowB b then 1 else 0 := by decide
  unfold traceWord
  rw [← Fintype.prod_sum]
  simp_rw [one]
  rw [prod_ite_zero]
  simp [F.matchCol]

/-- The digit map is shared across all outer columns. On a nonzero trace
    term both word coordinates feeding it are forced. -/
theorem traceValue (j e : Fin J) (r : Fin R) (k : Fin t)
    (h : Fin R) (b : Fin t) (c : Fin M → Fin 4) :
    traceWord (F.A j r) (F.B e k) c * value F c h b =
      traceWord (F.A j r) (F.B e k) c *
        (F.p (rowA ∘ F.A j r) h * F.q (colB ∘ F.B e k) b) := by
  by_cases hz : traceWord (F.A j r) (F.B e k) c = 0
  · simp [hz]
  have paired (i : Fin M) :
      colB (F.B e k i) = rowC (c i) ∧ colC (c i) = rowA (F.A j r i) := by
    by_contra hn
    exact hz (prod_eq_zero (mem_univ i) (by simp [traceCoeff, hn]))
  have hq : rowC ∘ c = colB ∘ F.B e k := funext fun i => (paired i).1.symm
  have hp : colC ∘ c = rowA ∘ F.A j r := funext fun i => (paired i).2
  have hc : (∑ i, mark (rowC (c i)) 2) = (d : ℤ) := by
    rw [← F.digitWeight e k]
    exact sum_congr rfl fun i _ => by rw [(paired i).1]
  rw [value, if_pos hc, hq, hp]

theorem onWords (j e : Fin J) (r : Fin R) (k : Fin t) (h : Fin R) (b : Fin t) :
    (∑ l ∈ kept M m, X F l j r * Y F l e k * weight F l h b) =
      if j = e then F.p (rowA ∘ F.A j r) h * F.q (colB ∘ F.B e k) b else 0 := by
  have eq (c : Fin M → Fin 4) :
      (∑ l ∈ kept M m, X F l j r * Y F l e k * Z l c * value F c h b) =
        traceWord (F.A j r) (F.B e k) c *
          (F.p (rowA ∘ F.A j r) h * F.q (colB ∘ F.B e k) b) := by
    rw [← sum_mul, ← traceValue]
    by_cases hc : (∑ i, mark (rowC (c i)) 2) = (d : ℤ)
    · exact congrArg (fun x => x * value F c h b)
        (pruned (F.A j r) (F.B e k) c ((F.rowWeight e k).trans (F.colWeight j r).symm)
          (hc.trans (F.digitWeight e k).symm) (F.free j r))
    · simp [value, hc]
  simp only [weight, mul_sum, ← mul_assoc]
  rw [sum_comm]
  simp_rw [eq]
  rw [← sum_mul, sumTrace]
  split <;> simp

#print axioms onWords


theorem onTerms (j e : Fin J) (r : Fin R) (k : Fin t) (h : Fin R) (b : Fin t) :
    (∑ l : Fin N, (X F (term F l).val j r : ℝ) * (Y F (term F l).val e k : ℝ) *
      (weight F (term F l).val h b : ℝ)) =
    if j = e then (F.p (rowA ∘ F.A j r) h : ℝ) * (F.q (colB ∘ F.B e k) b : ℝ) else 0 := by
  let v (l : Fin M → Fin 5) := (X F l j r : ℝ) * (Y F l e k : ℝ) * (weight F l h b : ℝ)
  rw [(term F).sum_comp (fun l => v l.val), sum_coe_sort (kept M m) v]
  unfold v
  simpa only [Int.cast_sum, Int.cast_mul, Int.cast_ite, Int.cast_zero] using
    congrArg (fun a : ℤ => (a : ℝ)) (onWords F j e r k h b)

def toDigit : Digit t R J N M where
  w l := weight F (term F l).val
  D l i j := ∑ r, F.U j i r * (X F (term F l).val j r : ℝ)
  v l e := ∑ k, F.V e k * (Y F (term F l).val e k : ℝ)
  small l := small F (term F l).val
  unit := by
    intro h b i j e
    calc
      _ = ∑ r, ∑ k, F.U j i r * F.V e k *
          (∑ l : Fin N, (X F (term F l).val j r : ℝ) * (Y F (term F l).val e k : ℝ) *
            (weight F (term F l).val h b : ℝ)) := by
        simp only [mul_sum, sum_mul]
        rw [sum_comm]
        conv_rhs => rw [sum_comm]
        refine sum_congr rfl fun k _ => ?_
        rw [sum_comm]
        refine sum_congr rfl fun r _ => sum_congr rfl fun l _ => ?_
        ring
      _ = _ := by
        simp_rw [onTerms]
        by_cases he : j = e
        · calc
            _ = (∑ r, F.U j i r * (F.p (rowA ∘ F.A j r) h : ℝ)) *
                (∑ k, F.V e k * (F.q (colB ∘ F.B e k) b : ℝ)) := by
              rw [sum_mul]
              refine sum_congr rfl fun r _ => ?_
              rw [mul_sum]
              refine sum_congr rfl fun k _ => ?_
              simp only [if_pos he]
              ring
            _ = _ := by rw [F.left, F.right]; split <;> simp [he]
        · simp [he]

end Words

/-- No decoder, cost bound, schedule or pruned tensor identity is assumed.
    The premises are just the separate local word systems with common bases at the prescribed dimensions. -/
def LocalData : Prop :=
  ∀ t : ℕ, 65536 ≤ t → ∀ d : ℕ, 2*t ≤ 2^d → 2^d ≤ 4*t →
    let m := t / 64
    Nonempty (Words.Supports (m+2*d) m d (rows m d) (cols m d) t)

theorem fromBases (data : LocalData) (u : ℕ) (hu : 0 < u)
    (big : 1048576 < Nat.log 2 u) :
    ∃ s storage : ℕ, Nat.log 2 u * s ≤ 1048576*u^2 ∧ s < u^2 ∧
      storage ≤ u^3 ∧ ListScheme u s storage := by
  apply simultaneous _ u hu big
  intro t ht d lo hi
  obtain ⟨F⟩ := data t ht d lo hi
  exact ⟨Words.toDigit ⟨F, Words.countKept _ _⟩⟩

#print axioms fromBases


/- A concrete interface test with two columns, two free row words in each,
   two digit weights, and 124 retained paths out of 125. The two columns
   share both bases. Here the chosen dimensions are for testing only. -/
namespace Example
open Words FixedCounts

def a (j r : Fin 2) : Fin 3 → Fin 5 :=
  ![0, 0, if j = 0 then (if r = 0 then 1 else 3) else (if r = 0 then 2 else 4)]

def b (e k : Fin 2) : Fin 3 → Fin 4 :=
  ![if k = 0 then 1 else 0, if k = 0 then 0 else 1, if e = 0 then 2 else 3]

def test : Supports 3 1 1 2 2 2 where
  A := a
  B := b
  matchCol := by decide
  colWeight := by intro j r; fin_cases j <;> fin_cases r <;> simp only [Fin.sum_univ_succ] <;> decide
  rowWeight := by intro e k; fin_cases e <;> fin_cases k <;> simp only [Fin.sum_univ_succ] <;> decide
  digitWeight := by intro e k; fin_cases e <;> fin_cases k <;> simp only [Fin.sum_univ_succ] <;> decide
  free := by decide
  p w h := if w 2 = h.val+1 then 1 else 0
  q w h := if w ⟨h.val, by omega⟩ = 2 then 1 else 0
  bp := by intro w h; split <;> decide
  bq := by intro w h; split <;> decide
  U _ i r := if i = r then 1 else 0
  V _ k := 2^k.val
  left := by
    intro j i h
    fin_cases j <;> fin_cases i <;> fin_cases h <;>
      simp [Fin.sum_univ_succ, a, rowA] <;> decide
  right := by
    intro j h
    fin_cases j <;> fin_cases h <;>
      simp [Fin.sum_univ_succ, b, colB]

theorem miniature : Nonempty (Digit 2 2 2 124 3) := by
  have hc : (kept 3 1).card = 124 := by
    rw [countKept 1 1]
    unfold paths
    simp only [sum_range_succ]
    decide
  exact ⟨toDigit ⟨test, hc⟩⟩

/-- Supplying the same word for both columns violates the matching premise. -/
theorem repeatedColumn :
    ¬ (∀ j e r k : Fin 2, (∀ i, colA (a j r i) = rowB (b 0 k i)) ↔ j = e) := by
  intro h
  exact (by decide : (0 : Fin 2) ≠ 1) ((h 0 1 0 0).mp (by decide))

/-- Colliding decoder columns fail already at bit zero on one matrix unit. -/
theorem distinct {t R J N M : ℕ} (F : Digit t R J N M) (ht : 0 < t)
    (hR : 0 < R) (j e : Fin J) (he : ∀ l, F.v l j = F.v l e) : j = e := by
  by_contra hne
  have h := F.unit ⟨0,hR⟩ ⟨0,ht⟩ ⟨0,hR⟩ j j
  simp_rw [he] at h
  rw [F.unit, if_pos rfl, if_neg hne] at h
  simp at h

#print axioms miniature
#print axioms repeatedColumn
#print axioms distinct
end Example

end
end SlqAssembly
