import AllSigns
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Option
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Choose
import Mathlib.Tactic.NormNum

/- Independent review of the full-grid lift. The inputs are the sign response
   identity with a common address, and the signed outer identities. -/
noncomputable section
namespace CommonGrid
open Finset

def pm (b : Bool) : ℝ := if b then 1 else -1

private theorem binary (f : ℕ) (a : ℤ) (ha : 0 ≤ a) (h : a < 2^f) :
    ∃ w : Fin f → Bool,
      (∑ i : Fin f, (2 : ℝ)^i.val * pm (w i)) = 2 * (a : ℝ) - (2^f - 1) := by
  induction f generalizing a with
  | zero =>
    rw [pow_zero] at h
    have : a = 0 := by omega
    exact ⟨fun _ => false, by simp [this]⟩
  | succ f ih =>
    rw [pow_succ] at h
    by_cases small : a < 2^f
    · obtain ⟨w, hw⟩ := ih _ ha small
      refine ⟨Fin.snoc (α := fun _ => Bool) w false, ?_⟩
      rw [Fin.sum_univ_castSucc]
      simp only [Fin.snoc_castSucc, Fin.coe_castSucc, Fin.snoc_last, Fin.val_last, hw]
      rw [pow_succ]
      norm_num [pm]
      ring
    · obtain ⟨w, hw⟩ := ih (a - 2^f) (by omega) (by omega)
      refine ⟨Fin.snoc (α := fun _ => Bool) w true, ?_⟩
      rw [Fin.sum_univ_castSucc]
      simp only [Fin.snoc_castSucc, Fin.coe_castSucc, Fin.snoc_last, Fin.val_last, hw]
      rw [pow_succ]
      norm_num [pm]
      ring

/-- One constant positive word, one high bit, and f low bits. -/
abbrev Call (f : ℕ) := Option (Option (Fin f))

def weight {f : ℕ} : Call f → ℝ
  | none => -1 / 2
  | some none => -(2^f) / 2
  | some (some i) => 2^i.val / 2

theorem signedDigits {f : ℕ} (a : ℤ) (fit : |a| < 2^f) :
    ∃ w : Call f → Bool, w none = true ∧
      (∑ d, weight d * pm (w d)) = (a : ℝ) := by
  have bounds := abs_lt.mp fit
  let high := decide (a < 0)
  let low := if a < 0 then a + 2^f else a
  have h : 0 ≤ low ∧ low < 2^f := by unfold low; split <;> omega
  obtain ⟨w, hw⟩ := binary f low h.1 h.2
  refine ⟨fun d => match d with
    | none => true
    | some none => high
    | some (some i) => w i, rfl, ?_⟩
  rw [Fintype.sum_option, Fintype.sum_option]
  simp only [weight, div_mul_eq_mul_div]
  simp only [div_eq_mul_inv, ← Finset.sum_mul, hw]
  by_cases neg : a < 0 <;> simp [high, pm, low, neg] <;> ring

/-- Collapse repeated calls before decoding. The image set has no output index. -/
theorem merge {C B X O : Type} [Fintype C] (label : C → B)
    (coeff : O → C → ℝ) (read : B → X → ℝ) :
    ∃ S : Finset B, S.card ≤ Fintype.card C ∧ ∃ a : O → B → ℝ, ∀ o x,
      (∑ l ∈ S, a o l * read l x) = ∑ c, coeff o c * read (label c) x := by
  classical
  let S := univ.image label
  refine ⟨S, card_image_le.trans (le_of_eq card_univ),
    fun o l => ∑ c, if label c = l then coeff o c else 0, ?_⟩
  intro o x
  simp only [sum_mul, ite_mul, zero_mul]
  rw [Finset.sum_comm]
  apply sum_congr rfl
  intro c hc
  rw [Finset.sum_ite_eq, if_pos (show label c ∈ S from mem_image_of_mem _ hc)]

/-- Exact scalar identities of grid.md (8) on an integer box. -/
structure Stage (R K P : Type) [Fintype P] [DecidableEq K] (t f : ℕ) where
  mat : P → R → K → ℝ
  out : P → K → ℝ
  addr : P → (R → ℤ) → ℤ
  fit : ∀ b : R → ℤ, (∀ r, |b r| < 2^t) → ∀ l, |addr l b| < 2^f
  exactRead : ∀ b : R → ℤ, (∀ r, |b r| < 2^t) → ∀ r k e,
    (∑ l, (addr l b : ℝ) * mat l r k * out l e) = b r * (if k = e then 1 else 0 : ℝ)

variable {R K P I J H Y : Type} [Fintype P] [DecidableEq K] {t f : ℕ}

/-- A path feeds its whole vector into the next stage, with no linearity
    assumption on either signed address map. -/
def Stage.chain {R' K' P' : Type} [Fintype P'] [DecidableEq K'] {g : ℕ}
    (A : Stage R K P t f) (B : Stage R' K' P' f g) :
    Stage (R × R') (K × K') (P × P') t g where
  mat l r k := A.mat l.1 r.1 k.1 * B.mat l.2 r.2 k.2
  out l k := A.out l.1 k.1 * B.out l.2 k.2
  addr l b := B.addr l.2 fun s => A.addr l.1 fun r => b (r, s)
  fit b hb l := B.fit _ (fun s => A.fit _ (fun r => hb (r, s)) l.1) l.2
  exactRead b hb r k e := by
    rw [Fintype.sum_prod_type]
    let y (l : P) (s : R') := A.addr l fun i => b (i, s)
    let δ (a b : K') : ℝ := if a = b then 1 else 0
    calc
      _ = ∑ l, ((y l r.2 : ℝ) * A.mat l r.1 k.1 * A.out l e.1) * δ k.2 e.2 := by
        apply sum_congr rfl
        intro l _
        have eq := B.exactRead (y l) (fun s => A.fit _ (fun i => hb (i, s)) l) r.2 k.2 e.2
        calc
          _ = (∑ m, (B.addr m (y l) : ℝ) * B.mat m r.2 k.2 * B.out m e.2) *
              (A.mat l r.1 k.1 * A.out l e.1) := by
            rw [sum_mul]
            apply sum_congr rfl
            intro m _
            dsimp [y]
            ring
          _ = _ := by rw [eq]; unfold δ; ring
      _ = _ := by
        rw [← sum_mul]
        have eq := A.exactRead (fun i => b (i,r.2)) (fun i => hb (i,r.2)) r.1 k.1 e.1
        unfold y δ
        rw [eq]
        by_cases h : k.2 = e.2 <;> simp [Prod.ext_iff, h]

/-- Sign scheme in the form supplied by SignedDictionary.allSigns, using
    true for a positive sign and false for a negative one. -/
structure Signs (I J H Y : Type) [Fintype I] [Fintype H] where
  form : H → Y → (I → J → ℝ) →ₗ[ℝ] ℝ
  address : (I → Bool) → H → Y
  coeff : (I → Bool) → J → H → ℝ
  exactRead : ∀ z W j,
    (∑ h, coeff z j h * form h (address z h) W) = ∑ i, pm (z i) * W i j

variable [Fintype I] [Fintype H]

private theorem fromSigns (S : Signs I J H Y) (y : I → ℤ)
    (w : Call f → I → Bool) (digits : ∀ i, (∑ d, weight d * pm (w d i)) = y i)
    (W : I → J → ℝ) (j : J) :
    (∑ d, ∑ h, weight d * S.coeff (w d) j h * S.form h (S.address (w d) h) W) =
      ∑ i, (y i : ℝ) * W i j := by
  simp_rw [mul_assoc, ← mul_sum, S.exactRead, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  simp_rw [← mul_assoc, ← sum_mul, digits]

variable [Fintype R] [Fintype K]

/-- A fixed linear preprocessing map for each path. -/
def mix (A : Stage R K P t f) (l : P) :
    (R → K → I → J → ℝ) →ₗ[ℝ] (I → J → ℝ) where
  toFun U i j := ∑ r, ∑ k, A.mat l r k * U r k i j
  map_add' U V := by ext; simp [mul_add, sum_add_distrib]
  map_smul' x U := by ext; simp [mul_sum, mul_left_comm]

theorem pathSum (A : Stage R K P t f)
    (a : R → I → ℤ) (ha : ∀ r i, |a r i| < 2^t)
    (U : R → K → I → J → ℝ) (e : K) (j : J) :
    (∑ l, A.out l e * ∑ i, (A.addr l (fun r => a r i) : ℝ) * mix A l U i j) =
      ∑ r, ∑ i, (a r i : ℝ) * U r e i j := by
  rw [sum_comm (f := fun r i => (a r i : ℝ) * U r e i j)]
  simp only [mix, LinearMap.coe_mk, AddHom.coe_mk, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  apply sum_congr rfl
  intro r _
  rw [sum_comm]
  calc
    _ = ∑ k, (∑ l, (A.addr l (fun s => a s i) : ℝ) * A.mat l r k * A.out l e) *
        U r k i j := by
      simp only [sum_mul]
      apply sum_congr rfl
      intro k _
      apply sum_congr rfl
      intro l _
      ring
    _ = _ := by simp [A.exactRead _ (fun r => ha r i), mul_ite, ite_mul]

abbrev Tile (R K I J : Type) := R → K → I → J → ℝ
abbrev Label (P H Y : Type) := P × H × Y
abbrev Probe (P H : Type) (f : ℕ) := P × Call f × H

def bank (A : Stage R K P t f) (S : Signs I J H Y) (b : Label P H Y) :
    Tile R K I J →ₗ[ℝ] ℝ := (S.form b.2.1 b.2.2).comp (mix A b.1)

/-- Fix the bank before the request. Only the decoder coefficients depend
    on the output coordinate. The same label function works for all of them. -/
theorem tile (A : Stage R K P t f) (S : Signs I J H Y)
    (a : R → I → ℤ) (ha : ∀ r i, |a r i| < 2^t) :
    ∃ (label : Probe P H f → Label P H Y) (c : K → J → Probe P H f → ℝ),
      ∀ (U : Tile R K I J) e j,
        (∑ b, c e j b * bank A S (label b) U) = ∑ r, ∑ i, (a r i : ℝ) * U r e i j := by
  let y (l : P) (i : I) := A.addr l (fun r => a r i)
  have bits (l : P) (i : I) := signedDigits (y l i) (A.fit _ (fun r => ha r i) l)
  choose word _ digits using bits
  let z (l : P) (d : Call f) (i : I) := word l i d
  refine ⟨fun b => (b.1, b.2.2, S.address (z b.1 b.2.1) b.2.2),
    fun e j b => A.out b.1 e * (weight b.2.1 * S.coeff (z b.1 b.2.1) j b.2.2), ?_⟩
  intro U e j
  rw [← pathSum A a ha, Fintype.sum_prod_type]
  apply sum_congr rfl
  intro l _
  rw [Fintype.sum_prod_type]
  have part := fromSigns S (y l) (z l) (digits l) (mix A l U) j
  apply Eq.trans _ (congrArg (A.out l e * ·) part)
  simp only [bank, LinearMap.comp_apply, mul_assoc, mul_sum]

variable {T V : Type}
abbrev Padded (T V R K I J : Type) := T → V → Tile R K I J
abbrev Stock (T V P H Y : Type) := T × V × Label P H Y

def select (r : T) (k : V) : Padded T V R K I J →ₗ[ℝ] Tile R K I J where
  toFun W := W r k
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- The common bank and the union of distinct labels across all tiles, paths,
    digit calls and sign slots. T and V are the two sets of tile indices. -/
def GridReads (T V R K P I J H Y : Type) [Fintype T] [Fintype V] [Fintype P]
    [Fintype H] [Fintype Y] [Fintype R] [Fintype I] (t f : ℕ) : Prop :=
    Fintype.card (Stock T V P H Y) =
      Fintype.card T * Fintype.card V * Fintype.card P * Fintype.card H * Fintype.card Y ∧
    ∃ M : Stock T V P H Y → Padded T V R K I J →ₗ[ℝ] ℝ,
      ∀ a : T → R → I → ℤ, (∀ x r i, |a x r i| < 2^t) →
      ∃ L : Finset (Stock T V P H Y),
        L.card ≤ Fintype.card T * Fintype.card V * Fintype.card P * (f+2) * Fintype.card H ∧
      ∃ c : (V × K × J) → Stock T V P H Y → ℝ, ∀ o W,
        (∑ l ∈ L, c o l * M l W) =
        ∑ x, ∑ r, ∑ i, (a x r i : ℝ) * W x o.1 r o.2.1 i o.2.2

theorem padded [Fintype T] [Fintype V] [Fintype Y]
    (A : Stage R K P t f) (S : Signs I J H Y) : GridReads T V R K P I J H Y t f := by
  classical
  let M (l : Stock T V P H Y) : Padded T V R K I J →ₗ[ℝ] ℝ :=
    (bank A S l.2.2).comp (select l.1 l.2.1)
  refine ⟨by simp [Stock, Label, mul_assoc], M, ?_⟩
  intro a ha
  choose label decode correct using (fun x => tile A S (a x) (ha x))
  let path (b : T × V × Probe P H f) : Stock T V P H Y :=
    (b.1, b.2.1, label b.1 b.2.2)
  let factor (o : V × K × J) (b : T × V × Probe P H f) :=
    if o.1 = b.2.1 then decode b.1 o.2.1 o.2.2 b.2.2 else 0
  obtain ⟨L, card, c, eq⟩ := merge path factor (fun l W => M l W)
  refine ⟨L, ?_, c, ?_⟩
  · simpa [Probe, Call, mul_assoc, Nat.add_assoc] using card
  intro o W
  rw [eq, Fintype.sum_prod_type]
  apply sum_congr rfl
  intro x _
  rw [Fintype.sum_prod_type, sum_eq_single o.1]
  · simpa [factor, M, path, select] using correct x (W x o.1) o.2.1 o.2.2
  · intro v _ hv
    simp [factor, Ne.symm hv]
  · simp


open QuadraticTag in
/-- Instantiate the inner premise from the pinned parent. Only the outer
    stage, the finite sizes and the choice of tiling remain as inputs. -/
theorem withMinor (T V X C : Type) [Fintype T] [Fintype V] [Fintype X]
    [DecidableEq X] [Fintype C] [LinearOrder C] (b : ℕ)
    (fit : 2 * Fintype.card X ≤ 2^b) (hs : Fintype.card C = 4*(8*b))
    (A : Stage R K P t f) :
    Fintype.card (G X C) = 2^(2 * Fintype.card X * Fintype.card C) ∧
    Fintype.card (G X C) ≤ 2 * Fintype.card ↥(SignedDictionary.keep X C b) ∧
    GridReads T V R K P (X × X) ↥(SignedDictionary.keep X C b) (G X C) (G X C) t f := by
  obtain ⟨size, half, form, coeff, response⟩ := SignedDictionary.allSigns b fit hs
  let bits (z : X × X → Bool) (i : X × X) : F := if z i then 0 else 1
  refine ⟨size, half, padded A
    ⟨form, fun z => SignedDictionary.addr (bits z), fun z => coeff (bits z), ?_⟩⟩
  intro z W j
  rw [response]
  apply sum_congr rfl
  intro i _
  cases h : z i <;> simp [SignedDictionary.pm, pm, bits, h, F]

abbrev Square (u : ℕ) := Fin u → Fin u → ℝ

def unit {u : ℕ} (i j : Fin u) : Square u :=
  fun r s => if i = r ∧ j = s then 1 else 0

private theorem byUnits {u : ℕ} (m : Square u →ₗ[ℝ] ℝ) (W : Square u) :
    (∑ r, ∑ s, m (unit r s) * W r s) = m W := by
  have eq : (∑ r, ∑ s, W r s • unit r s) = W := by
    funext i j
    simp [sum_apply, unit, ite_and, mul_ite]
  apply Eq.trans _ (congrArg m eq)
  simp [map_sum, mul_comm]

open Classical in
def pad {u : ℕ} (row : Fin u ↪ T × R × I) (col : Fin u ↪ V × K × J) :
    Square u →ₗ[ℝ] Padded T V R K I J where
  toFun W x y r k i j :=
    ∑ a, if row a = (x,r,i) then ∑ b, if col b = (y,k,j) then W a b else 0 else 0
  map_add' W Z := by
    funext x y r k i j
    simp only [Pi.add_apply, ← sum_add_distrib]
    apply sum_congr rfl
    intro a _
    split
    · rw [← sum_add_distrib]
      apply sum_congr rfl
      intro b _
      split <;> simp
    · simp
  map_smul' c W := by
    funext x y r k i j
    simp [mul_sum, mul_ite]

/-- Convert the padded identity to one list and actual square coefficient
    matrices. In particular, a partial last tile needs no extra readings. -/
theorem square [Fintype T] [Fintype V] [Fintype Y] [Fintype J] {u : ℕ}
    (transfer : GridReads T V R K P I J H Y t f)
    (rows : u ≤ Fintype.card T * Fintype.card R * Fintype.card I)
    (cols : u ≤ Fintype.card V * Fintype.card K * Fintype.card J) (bits : u^4 ≤ 2^t) :
    ∃ D : Stock T V P H Y → Square u,
      ∀ a : Fin u → Fin (u^4), ∃ L : Finset (Stock T V P H Y),
        L.card ≤ Fintype.card T * Fintype.card V * Fintype.card P * (f+2) * Fintype.card H ∧
        ∃ c : Fin u → Stock T V P H Y → ℝ, ∀ (W : Square u) b,
          (∑ l ∈ L, c b l * ∑ r, ∑ s, D l r s * W r s) = ∑ r, ((a r).val : ℝ) * W r b := by
  classical
  obtain ⟨row : Fin u ↪ T × R × I⟩ :=
    Function.Embedding.nonempty_of_card_le (α := Fin u) (β := T × R × I)
      (by simpa [mul_assoc] using rows)
  obtain ⟨col : Fin u ↪ V × K × J⟩ :=
    Function.Embedding.nonempty_of_card_le (α := Fin u) (β := V × K × J)
      (by simpa [mul_assoc] using cols)
  obtain ⟨_, M, query⟩ := transfer
  let m (l : Stock T V P H Y) := (M l).comp (pad row col)
  refine ⟨fun l r s => m l (unit r s), ?_⟩
  intro a
  let z := Function.extend row (fun r => ((a r).val : ℤ)) (fun _ => 0)
  have onRow (r : Fin u) : z (row r) = (a r).val := row.injective.extend_apply _ _ r
  have fit (p : T × R × I) : |z p| < 2^t := by
    by_cases hp : ∃ r, row r = p
    · obtain ⟨r, rfl⟩ := hp
      rw [onRow, abs_of_nonneg (Int.natCast_nonneg _)]
      exact_mod_cast lt_of_lt_of_le (a r).isLt bits
    · unfold z
      rw [Function.extend_apply' _ _ _ hp, abs_zero]
      exact pow_pos (by decide) _
  obtain ⟨L, bound, c, eq⟩ := query (fun x r i => z (x,r,i)) (fun x r i => fit _)
  refine ⟨L, bound, fun b => c (col b), ?_⟩
  intro W b
  simp_rw [byUnits]
  apply Eq.trans (eq (col b) (pad row col W))
  calc
    _ = ∑ p : T × R × I, (z p : ℝ) *
        (∑ r, if row r = p then W r b else 0) := by
      simp [Fintype.sum_prod_type, pad, col.injective.eq_iff]
    _ = _ := by
      simp_rw [mul_sum, mul_ite, mul_zero]
      rw [sum_comm]
      simp [onRow]

#print axioms signedDigits
#print axioms Stage.chain
#print axioms merge
#print axioms tile
#print axioms padded
#print axioms withMinor
#print axioms square
end CommonGrid
end
