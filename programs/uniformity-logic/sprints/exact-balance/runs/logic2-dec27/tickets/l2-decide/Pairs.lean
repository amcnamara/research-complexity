import Mathlib.Data.Finset.Prod

/-!
A prefix table counts B at positive sizes. At consecutive image points the same
label b is repeated. A wrong majority of paired differences forces distinct bad
entries, even for a table that is neither coherent nor monotone.
-/
namespace BalancePairs
open Finset

def pref (B : ℕ → ℤ) : ℕ → ℤ
  | 0 => 0
  | n+1 => pref B n + B (n+1)

variable {S : ℕ → ℕ} {B : ℕ → ℤ} {a G q X : ℕ} {b : ℤ}

theorem flat (hs : StrictMono S)
    (image : ∀ n, B n ≠ 0 → ∃ j, n = S j)
    (i t : ℕ) (ht : S i + t < S (i+1)) :
    pref B (S i + t) = pref B (S i) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    have hz : B (S i + t + 1) = 0 := by
      by_contra hn
      obtain ⟨j, he⟩ := image _ hn
      by_cases h : j ≤ i
      · have := hs.monotone h
        omega
      · have := hs.monotone (show i+1 ≤ j by omega)
        omega
    rw [← Nat.add_assoc, pref, hz, add_zero]
    exact ih (by omega)

theorem span (hs : StrictMono S)
    (image : ∀ n, B n ≠ 0 → ∃ j, n = S j)
    (i l : ℕ) (labels : ∀ j, a ≤ j → j < a+4*q → B (S j) = b)
    (lo : a ≤ i) (hi : i+l < a+4*q) :
    pref B (S (i+l)) = pref B (S i) + l * b := by
  induction l with
  | zero => simp
  | succ l ih =>
    have h : S (i+l) < S (i+l+1) := hs (by omega)
    obtain ⟨t, he⟩ : ∃ t, S (i+l+1) = S (i+l)+t+1 :=
      ⟨S (i+l+1) - S (i+l) - 1, by omega⟩
    have lab := labels (i+l+1) (by omega) (by omega)
    rw [Nat.add_succ, he, pref, ← he, lab, flat hs image (i+l) t (by omega),
      ih (by omega), Int.natCast_add, Int.natCast_one, Int.add_mul, Int.one_mul, Int.add_assoc]

def pairs (q G : ℕ) := range (2*q) ×ˢ range G
def left (S : ℕ → ℕ) (a : ℕ) (u : ℕ × ℕ) := S (a+u.1) + u.2
def right (S : ℕ → ℕ) (a q : ℕ) (u : ℕ × ℕ) := S (a+u.1+2*q) + u.2

def large (B H : ℕ → ℤ) (q n : ℕ) : Prop :=
  2 * H n + (q : ℤ) ≤ 2 * pref B n ∨ 2 * pref B n + (q : ℤ) ≤ 2 * H n

instance (B H : ℕ → ℤ) (q n : ℕ) : Decidable (large B H q n) := by
  unfold large
  infer_instance

def vote (S : ℕ → ℕ) (H : ℕ → ℤ) (a q : ℕ) (u : ℕ × ℕ) : ℤ :=
  if H (left S a u) + q ≤ H (right S a q u) then 1 else 0

theorem endpoint (hs : StrictMono S)
    (image : ∀ n, B n ≠ 0 → ∃ j, n = S j)
    (labels : ∀ j, a ≤ j → j < a+4*q → B (S j) = b)
    (gap : ∀ j, a ≤ j → j < a+4*q → S j + G ≤ S (j+1))
    (bit : b = 0 ∨ b = 1) (H : ℕ → ℤ) {u : ℕ × ℕ} (hu : u ∈ pairs q G)
    (miss : vote S H a q u ≠ b) :
    large B H q (left S a u) ∨ large B H q (right S a q u) := by
  simp only [pairs, mem_product, mem_range] at hu
  have g := gap (a+u.1) (by omega) (by omega)
  have g' := gap (a+u.1+2*q) (by omega) (by omega)
  have dif : pref B (right S a q u) = pref B (left S a u) + ↑(2*q) * b := by
    unfold left right
    rw [flat hs image (a+u.1+2*q) u.2 (by omega), flat hs image (a+u.1) u.2 (by omega)]
    exact span hs image (a+u.1) (2*q) labels (by omega) (by omega)
  unfold large
  unfold vote at miss
  rcases bit with h | h <;> rw [h] at miss dif <;>
    simp only [Int.mul_zero, Int.mul_one] at dif <;>
    split at miss <;> omega

theorem distinct (hs : StrictMono S)
    (gap : ∀ j, a ≤ j → j < a+4*q → S j + G ≤ S (j+1))
    {i j t r : ℕ} (hi : a ≤ i ∧ i < a+4*q) (hj : a ≤ j ∧ j < a+4*q)
    (ht : t < G) (hr : r < G) (eq : S i + t = S j + r) :
    i = j ∧ t = r := by
  rcases Nat.lt_trichotomy i j with h | h | h
  · have := gap i hi.1 hi.2
    have := hs.monotone (show i+1 ≤ j by omega)
    omega
  · subst j
    omega
  · have := gap j hj.1 hj.2
    have := hs.monotone (show j+1 ≤ i by omega)
    omega

def pick (S : ℕ → ℕ) (B H : ℕ → ℤ) (a q : ℕ) (u : ℕ × ℕ) : ℕ :=
  if large B H q (left S a u) then left S a u else right S a q u

theorem loss (hs : StrictMono S)
    (image : ∀ n, B n ≠ 0 → ∃ j, n = S j)
    (labels : ∀ j, a ≤ j → j < a+4*q → B (S j) = b)
    (gap : ∀ j, a ≤ j → j < a+4*q → S j + G ≤ S (j+1))
    (bit : b = 0 ∨ b = 1) (cover : S (a+4*q) ≤ X) (H : ℕ → ℤ)
    (wrong : (pairs q G).card ≤ 2 * ((pairs q G).filter
      (fun u => vote S H a q u ≠ b)).card) :
    q * G ≤ ((range X).filter (large B H q)).card := by
  have bound : ((pairs q G).filter (fun u => vote S H a q u ≠ b)).card ≤
      ((range X).filter (large B H q)).card := by
    apply card_le_card_of_injOn (pick S B H a q)
    · intro u hu
      obtain ⟨mem, miss⟩ := mem_filter.mp hu
      have h := endpoint hs image labels gap bit H mem miss
      simp only [pairs, mem_product, mem_range] at mem
      apply mem_filter.mpr
      constructor
      · apply mem_range.mpr
        have := gap (a+u.1) (by omega) (by omega)
        have := gap (a+u.1+2*q) (by omega) (by omega)
        have := hs.monotone (show a+u.1+1 ≤ a+4*q by omega)
        have := hs.monotone (show a+u.1+2*q+1 ≤ a+4*q by omega)
        unfold pick left right
        split <;> omega
      · unfold pick
        split
        · assumption
        · exact h.resolve_left (by assumption)
    · intro u hu v hv he
      simp only [Finset.mem_coe, mem_filter, pairs, mem_product, mem_range] at hu hv
      unfold pick left right at he
      split at he <;> split at he <;>
        obtain ⟨e, f⟩ := distinct hs gap (by omega) (by omega) hu.1.2 hv.1.2 he <;>
        exact Prod.ext (by omega) f
  have sz : (pairs q G).card = 2 * (q * G) := by
    rw [pairs, card_product, card_range, card_range, mul_assoc]
  rw [sz] at wrong
  omega

-- Resolve ties in favor of one, including the degenerate empty vote.
def majority {ι : Type} (F : Finset ι) (v : ι → ℤ) : ℤ :=
  if F.card ≤ 2 * (F.filter (fun i => v i = 1)).card then 1 else 0

theorem half {ι : Type} (F : Finset ι) (v : ι → ℤ)
    (bit : b = 0 ∨ b = 1) (miss : majority F v ≠ b) :
    F.card ≤ 2 * (F.filter (fun u => v u ≠ b)).card := by
  have sub : F.filter (fun i => v i = 1) ⊆ F.filter (fun i => v i ≠ 0) := by
    intro u hu
    obtain ⟨mem, val⟩ := mem_filter.mp hu
    exact mem_filter.mpr ⟨mem, by omega⟩
  have h := card_le_card sub
  have part := filter_card_add_filter_neg_card_eq_card (s := F) (fun i => v i = 1)
  change (F.filter (fun i => v i = 1)).card +
    (F.filter (fun i => v i ≠ 1)).card = F.card at part
  unfold majority at miss
  rcases bit with h0 | h1 <;> subst b <;> split at miss <;> omega

theorem table (hs : StrictMono S)
    (image : ∀ n, B n ≠ 0 → ∃ j, n = S j)
    (labels : ∀ j, a ≤ j → j < a+4*q → B (S j) = b)
    (gap : ∀ j, a ≤ j → j < a+4*q → S j + G ≤ S (j+1))
    (bit : b = 0 ∨ b = 1) (cover : S (a+4*q) ≤ X) (H : ℕ → ℤ)
    (miss : majority (pairs q G) (vote S H a q) ≠ b) :
    q * G ≤ ((range X).filter (large B H q)).card :=
  loss hs image labels gap bit cover H (half _ _ bit miss)

-- A second way to place pairs.  No consecutive block of true ticks is assumed.
-- The two contiguous sampling windows start at lo, hi.  On a yes seed the count
-- increases by at least 4*d, on a no seed it stays constant.
def compareWindows (H : ℕ → ℤ) (lo hi d i : ℕ) : ℤ :=
  if H (lo+i) + 2 * (d : ℤ) ≤ H (hi+i) then 1 else 0

theorem windows (B H : ℕ → ℤ) {lo hi d Q : ℕ}
    (disjoint : lo + Q ≤ hi) (bound : hi + Q ≤ X)
    (bit : b = 0 ∨ b = 1)
    (truth : ∀ i < Q,
      (b = 0 → pref B (lo+i) = pref B (hi+i)) ∧
      (b = 1 → pref B (lo+i) + 4 * (d : ℤ) ≤ pref B (hi+i)))
    (miss : majority (range Q) (compareWindows H lo hi d) ≠ b) :
    Q ≤ 2 * ((range X).filter (large B H (2*d))).card := by
  have h := half _ _ bit miss
  rw [card_range] at h
  apply h.trans
  apply Nat.mul_le_mul_left
  let f := fun i => if large B H (2*d) (lo+i) then lo+i else hi+i
  apply card_le_card_of_injOn f
  · intro i hi'
    simp only [mem_filter, mem_range] at hi'
    obtain ⟨lt, wrong⟩ := hi'
    obtain ⟨neg, pos⟩ := truth i lt
    apply mem_filter.mpr
    constructor
    · rw [mem_range]
      unfold f
      split <;> omega
    · unfold f
      split
      · assumption
      · rename_i near
        unfold large at near ⊢
        unfold compareWindows at wrong
        rcases bit with zero | one
        · have := neg zero
          split at wrong <;> omega
        · have := pos one
          split at wrong <;> omega
  · intro i hi' j hj' eq
    simp only [Finset.mem_coe, mem_filter, mem_range] at hi' hj'
    unfold f at eq
    split at eq <;> split at eq <;> omega

-- With one zero head, only the correct payload bit may be read by the
-- simultaneous left moves.  Each moved head can then be restored exactly.
theorem probe {ι : Type} (pos : ι → ℕ) (bit : ι → Bool) (z : ι) (g : Bool)
    (zero : ∀ i, pos i = 0 ↔ i = z) :
    (∀ i, bit i ≠ g → 0 < pos i) ↔ bit z = g := by
  constructor
  · intro legal
    by_contra diff
    exact (Nat.ne_of_gt (legal z diff)) ((zero z).mpr rfl)
  · intro hz i diff
    apply Nat.pos_of_ne_zero
    intro h
    exact diff (((zero i).mp h) ▸ hz)

theorem restore {ι : Type} (pos : ι → ℕ) (bit : ι → Bool) (z : ι)
    (zero : ∀ i, pos i = 0 ↔ i = z) (i : ι) :
    let step : ℕ := if bit i = bit z then 0 else 1
    pos i - step + step = pos i := by
  have legal := (probe pos bit z (bit z) zero).mpr rfl i
  dsimp
  split
  · simp
  · rename_i diff
    have := legal diff
    omega

#print axioms probe
#print axioms restore
#print axioms flat
#print axioms span
#print axioms endpoint
#print axioms distinct
#print axioms loss
#print axioms half
#print axioms table
#print axioms windows
end BalancePairs
