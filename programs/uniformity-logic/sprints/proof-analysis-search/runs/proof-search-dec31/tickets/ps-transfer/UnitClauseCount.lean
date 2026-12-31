import Mathlib.Data.Fintype.BigOperators
import Mathlib.Analysis.SpecialFunctions.Log.Base

/-!
Finite unit-clause count. All positions have the same names throughout the table.
A star is represented by `none`. A list is counted with its original order and length.
-/

namespace UnitClauseCount

open Finset

abbrev Word (n : ℕ) := Fin n → Bool
abbrev Entry (n : ℕ) := Fin n → Option Bool
abbrev Table (n : ℕ) := Word n → List (Entry n)

variable {n : ℕ}

def unset (p : Entry n) : ℕ := (univ.filter fun i => p i = none).card

def Agrees (p : Entry n) (x : Word n) : Prop :=
  ∀ i, p i = none ∨ some (x i) = p i

def allowed : Option Bool → Finset Bool
  | none => univ
  | some b => {b}

def face (p : Entry n) : Finset (Word n) :=
  Fintype.piFinset fun i => allowed (p i)

theorem mem_face {p : Entry n} {x : Word n} : x ∈ face p ↔ Agrees p x := by
  rw [face, Fintype.mem_piFinset, Agrees]
  apply forall_congr'
  intro i
  cases p i <;> simp [allowed]

theorem card_face (p : Entry n) : (face p).card = 2 ^ unset p := by
  have count (a : Option Bool) : (allowed a).card = if a = none then 2 else 1 := by
    cases a <;> simp [allowed]
  rw [face, Fintype.card_piFinset]
  simp_rw [count]
  rw [← Finset.prod_filter (fun i => p i = none) (fun _ => (2 : ℕ))]
  simp [unset]

def lists (L : Table n) : Finset (List (Entry n)) := univ.image L

def entries (R : Finset (List (Entry n))) : Finset (Entry n) :=
  R.biUnion List.toFinset

def Success (L : Table n) : Prop := ∀ x, ∃ p ∈ L x, Agrees p x
def Covers (R : Finset (List (Entry n))) : Prop :=
  ∀ x : Word n, ∃ p ∈ entries R, Agrees p x

theorem covers_of_success {L : Table n} (hs : Success L) : Covers (lists L) := by
  intro x
  obtain ⟨p, hp, ha⟩ := hs x
  exact ⟨p, mem_biUnion.mpr ⟨L x, mem_image_of_mem L (mem_univ x),
    List.mem_toFinset.mpr hp⟩, ha⟩

/-- Count each different partial assignment once, even across different lists. -/
theorem weighted_bound {R : Finset (List (Entry n))} (hc : Covers R) :
    2 ^ n ≤ ∑ p ∈ entries R, 2 ^ unset p := by
  have hall : (univ : Finset (Word n)) ⊆ (entries R).biUnion face := by
    intro x _
    obtain ⟨p, hp, ha⟩ := hc x
    exact mem_biUnion.mpr ⟨p, hp, mem_face.mpr ha⟩
  calc
    2 ^ n = (univ : Finset (Word n)).card := by simp [Word, Fintype.card_fun]
    _ ≤ ((entries R).biUnion face).card := card_le_card hall
    _ ≤ ∑ p ∈ entries R, (face p).card := card_biUnion_le
    _ = _ := by simp_rw [card_face]

/-- A common collection covering the signs suffices for the necessary inequality. -/
theorem capacity_bound {R : Finset (List (Entry n))} {A B r : ℕ}
    (hc : Covers R) (ha : R.card ≤ A)
    (hb : ∀ l ∈ R, List.length l ≤ B)
    (hu : ∀ l ∈ R, ∀ p ∈ l, unset p ≤ r) :
    2 ^ n ≤ A * B * 2 ^ r := by
  have hentry : (entries R).card ≤ A * B := by
    calc
      (entries R).card ≤ R.card * B :=
        card_biUnion_le_card_mul R List.toFinset B
          (fun l hl => l.toFinset_card_le.trans (hb l hl))
      _ ≤ A * B := Nat.mul_le_mul_right _ ha
  calc
    2 ^ n ≤ ∑ p ∈ entries R, 2 ^ unset p := weighted_bound hc
    _ ≤ ∑ _p ∈ entries R, 2 ^ r := by
      apply sum_le_sum
      intro p hp
      obtain ⟨l, hl, hpl⟩ := mem_biUnion.mp hp
      exact Nat.pow_le_pow_right (by decide) (hu l hl p (List.mem_toFinset.mp hpl))
    _ = (entries R).card * 2 ^ r := sum_const_nat (fun _ _ => rfl)
    _ ≤ _ := Nat.mul_le_mul_right _ hentry

/-- The two caps may be real upper bounds. They need not be actual counts. -/
theorem integer_bound {L : Table n} {h b : ℝ} {r : ℕ} (hr : r ≤ n)
    (hs : Success L) (ha : ((lists L).card : ℝ) ≤ 2 ^ h)
    (hb : ∀ l ∈ lists L, (l.length : ℝ) ≤ (n : ℝ) ^ b)
    (hu : ∀ l ∈ lists L, ∀ p ∈ l, unset p ≤ r) :
    2 ^ (n - r) ≤ ⌊(2 : ℝ) ^ h⌋₊ * ⌊(n : ℝ) ^ b⌋₊ := by
  have cap := capacity_bound (covers_of_success hs) (Nat.le_floor ha)
    (fun l hl => Nat.le_floor (hb l hl)) hu
  apply Nat.le_of_mul_le_mul_right _ (show 0 < 2 ^ r by positivity)
  rw [← pow_add, Nat.sub_add_cancel hr]
  exact cap

/-- Logarithmic form of the finite obstruction, including n = 1. -/
theorem information_bound {L : Table n} {h b : ℝ} {r : ℕ}
    (hn : 1 ≤ n) (hr : r ≤ n)
    (hs : Success L) (ha : ((lists L).card : ℝ) ≤ 2 ^ h)
    (hb : ∀ l ∈ lists L, (l.length : ℝ) ≤ (n : ℝ) ^ b)
    (hu : ∀ l ∈ lists L, ∀ p ∈ l, unset p ≤ r) :
    (n : ℝ) ≤ h + b * Real.logb 2 n + r := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hi := integer_bound hr hs ha hb hu
  have cap : (2 : ℝ) ^ (n - r) ≤ (2 : ℝ) ^ h * (n : ℝ) ^ b := by
    calc
      _ ≤ (⌊(2 : ℝ) ^ h⌋₊ : ℝ) * (⌊(n : ℝ) ^ b⌋₊ : ℝ) := by exact_mod_cast hi
      _ ≤ _ := mul_le_mul (Nat.floor_le (by positivity)) (Nat.floor_le (by positivity))
        (by positivity) (by positivity)
  have hlog := Real.logb_le_logb_of_le (show (1 : ℝ) < 2 by norm_num)
    (by positivity) cap
  rw [← Real.rpow_natCast, Real.logb_rpow (by norm_num) (by norm_num),
    Real.logb_mul (by positivity) (by positivity),
    Real.logb_rpow (by norm_num) (by norm_num),
    Real.logb_rpow_eq_mul_logb_of_pos hn', Nat.cast_sub hr] at hlog
  exact sub_le_iff_le_add.mp hlog

section Controls

/-- The one-bit caps with h = b = r = 0. -/
def Small (R : Finset (List (Entry 1))) : Prop :=
  R.card ≤ 1 ∧ (∀ l ∈ R, l.length ≤ 1) ∧ (∀ l ∈ R, ∀ p ∈ l, unset p ≤ 0)

/-- A separate collection per row works, but a common collection cannot. -/
theorem local_range_only :
    (∀ x : Word 1, ∃ R, Small R ∧ x ∈ (entries R).biUnion face) ∧
    ¬ (∃ R, Small R ∧ Covers R) := by
  constructor
  · let R₀ : Finset (List (Entry 1)) := {[fun _ => some false]}
    let R₁ : Finset (List (Entry 1)) := {[fun _ => some true]}
    have s₀ : Small R₀ := by simp [Small, R₀, unset]
    have s₁ : Small R₁ := by simp [Small, R₁, unset]
    have both : ∀ x : Word 1,
        x ∈ (entries R₀).biUnion face ∨ x ∈ (entries R₁).biUnion face := by
      intro x
      simp [entries, R₀, R₁, mem_face, Agrees, Fin.forall_fin_one]
    intro x
    exact (both x).elim (fun hx => ⟨R₀, s₀, hx⟩) (fun hx => ⟨R₁, s₁, hx⟩)
  · rintro ⟨R, ⟨ha, hb, hu⟩, hc⟩
    have := capacity_bound hc ha hb hu
    norm_num at this

theorem endpoints (p : Entry n) :
    (unset p = 0 → (face p).card = 1) ∧
    face (fun _ : Fin n => none) = univ := by
  constructor
  · intro h
    simp [card_face, h]
  · ext
    simp [mem_face, Agrees]

/-- Three lists of length two, each with exactly one unset position per entry. -/
theorem overlap_counts :
    let a : Entry 2 := ![some false, none]
    let b : Entry 2 := ![some true, none]
    let c : Entry 2 := ![none, some false]
    unset a = 1 ∧ unset b = 1 ∧ unset c = 1 ∧
    ((entries {[a, b]}).biUnion face).card = 4 ∧
    ((entries {[a, c]}).biUnion face).card = 3 ∧
    ((entries {[a, a]}).biUnion face).card = 2 := by
  decide

/-- Equality in the real bound can mask a strict integer obstruction. -/
theorem rounding :
    (2 : ℝ) = 1 / 2 + 1 / 2 * Real.logb 2 2 + 1 ∧
    ⌊(2 : ℝ) ^ (1 / 2 : ℝ)⌋₊ * ⌊(2 : ℝ) ^ (1 / 2 : ℝ)⌋₊ < 2 ^ (2 - 1) := by
  have hlog : Real.logb 2 2 = 1 := by simp
  have hf : ⌊(2 : ℝ) ^ (1 / 2 : ℝ)⌋₊ = 1 := by
    apply (Nat.floor_eq_iff (by positivity)).mpr
    constructor
    · simpa using Real.one_le_rpow (show (1 : ℝ) ≤ 2 by norm_num)
        (show (0 : ℝ) ≤ 1 / 2 by norm_num)
    · simpa [one_add_one_eq_two] using
        Real.rpow_lt_rpow_of_exponent_lt (show (1 : ℝ) < 2 by norm_num)
        (show (1 : ℝ) / 2 < 1 by norm_num)
  norm_num [hlog, hf]

end Controls

#print axioms card_face
#print axioms weighted_bound
#print axioms capacity_bound
#print axioms integer_bound
#print axioms information_bound
#print axioms local_range_only
#print axioms endpoints
#print axioms overlap_counts
#print axioms rounding

end UnitClauseCount
