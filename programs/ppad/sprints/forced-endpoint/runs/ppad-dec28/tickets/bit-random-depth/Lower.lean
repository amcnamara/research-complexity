import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Two elementary averaging arguments. The address and answer types
    permit any words and no assumption of wire consistency. -/
namespace RandomClock
open Finset
variable {Q A : Type}

def trace (next : List A → Q) (f : Q → A) : Nat → List A
  | 0 => []
  | k+1 =>
    let past := trace next f k
    f (next past) :: past

def probes (next : List A → Q) (f : Q → A) : Nat → List Q
  | 0 => []
  | k+1 => next (trace next f k) :: probes next f k

theorem size (next : List A → Q) (f : Q → A) (k : Nat) :
    (probes next f k).length = k := by
  induction k <;> simp_all [probes]

theorem agree (next : List A → Q) (f g : Q → A) (k : Nat)
    (h : ∀ q ∈ probes next f k, f q = g q) :
    trace next f k = trace next g k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    have sub := ih (fun q hq => h q (List.mem_cons_of_mem _ hq))
    have top := h (next (trace next f k)) (by simp [probes])
    simp only [trace]
    rw [top,sub]

def err (out want : Bool) : Nat := if out = want then 0 else 1

/-- Weight n on the long graph, weight one on each changed guard.
    Every deterministic tree loses weight at least n-k. -/
theorem pivots (n k : Nat) (next : List A → Q) (vote : List A → Bool)
    (f : Q → A) (g : Nat → Q → A) (record : Q → Nat)
    (locality : ∀ i ∈ range n, ∀ q, record q ≠ i → f q = g i q) :
    n ≤ k+n*err (vote (trace next f k)) true +
      ∑ i ∈ range n, err (vote (trace next (g i) k)) false := by
  let seen := ((probes next f k).map record).toFinset
  have small : seen.card ≤ k := (List.toFinset_card_le _).trans (by simp [size])
  cases e : vote (trace next f k) with
  | false =>
    simp only [err,Bool.false_eq_true,if_false,mul_one]
    omega
  | true =>
    let U := range n \ seen
    have count : n-k ≤ U.card := calc
      _ ≤ (range n).card - seen.card := by rw [card_range]; omega
      _ ≤ _ := le_card_sdiff _ _
    have lower : U.card ≤ ∑ i ∈ range n, err (vote (trace next (g i) k)) false := by
      calc
        _ = ∑ _i ∈ U, (1 : Nat) := by simp
        _ ≤ ∑ i ∈ U, err (vote (trace next (g i) k)) false := by
          apply sum_le_sum
          intro i hi
          obtain ⟨mem,miss⟩ := mem_sdiff.mp hi
          have h := agree next f (g i) k (by
            intro q hq
            apply locality _ mem
            intro eq
            exact miss (List.mem_toFinset.mpr (List.mem_map.mpr ⟨q,hq,eq⟩)))
          rw [← h,e]
          decide
        _ ≤ _ := sum_le_sum_of_subset (sdiff_subset)
    omega

/-- Weight transferred from good latent samples to actual errors.
    For each successful sample, at least one placement makes the replies
    identical on the two colours. The witnessing placement can depend on
    the sample and tree. The underlying product distribution does not. -/
theorem countPairs {Ω V : Type} (o good : Finset Ω) (v : Finset V)
    (sub : good ⊆ o) (half : o.card ≤ 2*good.card)
    (answer : Ω → V → Bool → Bool)
    (collision : ∀ a ∈ good, ∃ b ∈ v, answer a b true = answer a b false) :
    o.card ≤ 2 * ∑ a ∈ o, ∑ b ∈ v,
      (err (answer a b true) true + err (answer a b false) false) := by
  classical
  apply le_trans half
  apply Nat.mul_le_mul_left
  rw [show good.card = ∑ _ ∈ good, (1 : Nat) by simp]
  refine le_trans ?_ (sum_le_sum_of_subset sub)
  apply sum_le_sum
  intro a ha
  obtain ⟨b,hb,eq⟩ := collision a ha
  refine le_trans ?_ (single_le_sum (f := fun b =>
      err (answer a b true) true + err (answer a b false) false)
    (fun _ _ => Nat.zero_le _) hb)
  dsimp only
  rw [eq]
  cases answer a b false <;> decide

/-- Convert the count to the displayed exponent. M=2^(18t), J=2^(t+2). -/
theorem exponent (t s : Nat) (pos : 1 ≤ t) (cells : s ≤ t*t) :
    4*(2^(18*t))^(3*s)*(2^(t+2))^2 ≤ (2:Nat)^(62*t^3) := by
  rw [show (4 : Nat) = 2^2 by decide,← pow_mul,← pow_mul (2 : Nat) (t+2),
    ← pow_add,← pow_add]
  apply Nat.pow_le_pow_right (by decide)
  have h := Nat.mul_le_mul_left t cells
  have a := Nat.mul_le_mul_left t pos
  have b := Nat.mul_le_mul_left (t*t) pos
  nlinarith

#print axioms agree
#print axioms pivots
#print axioms countPairs
#print axioms exponent
end RandomClock
