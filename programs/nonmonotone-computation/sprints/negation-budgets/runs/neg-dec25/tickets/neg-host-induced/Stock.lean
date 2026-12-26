import AndTransfer
import Slots

/-! A uniform stock of hard restrictions suffices at every gate budget.
The geometric implementation of the stock is a separate hand argument. -/

namespace Cslib.Circuits.Boolean.Host
open Signed Convexity Cslib.BitString

open Cslib.CryptoNotes.MonotoneMatching

/-- Apply the same input-node charge to any predicate on the subgraphs that
accepts the positive instances and rejects the surplus instances. -/
theorem seed_cost {V : Type} [Nonempty V] {e r v : ℕ} {H : BipartiteGraph V}
    (slot : Fin e → Option (V × V)) (covers : ∀ z ∈ H, ∃ i, slot i = some z)
    (hard : HardToSeparate H (2 ^ (2*v)))
    (P : BipartiteGraph V → Prop) (g : BooleanFunction e)
    (computes : ∀ x, g x = true ↔ P (decode slot x))
    (yes : ∀ X ⊆ H, IsPerfectMatching X → P X)
    (no : ∀ X ⊆ H, HasSurplus X → ¬ P X)
    (test : IsTest r g) :
    2 ^ (2*v) < e + r + 2 := by
  classical
  obtain ⟨C, corr, size⟩ := NegationTransfer.exists_monotone_of_isTest test
  let d : V × V := Classical.arbitrary _
  let label (i : Fin e) := (slot i).getD d
  have h : (MonotoneCircuit.ofCircuit C label).DecidesWithin H P := by
    intro X sub
    rw [MonotoneCircuit.accepts_ofCircuit, corr]
    simp only [single, computes, label, round_trip slot covers d sub]
  have lb := hard (MonotoneCircuit.ofCircuit C label)
    ⟨fun X sub perf => (h X sub).2 (yes X sub perf),
      fun X sub sur acc => no X sub sur ((h X sub).1 acc)⟩
  rw [MonotoneCircuit.size_ofCircuit] at lb
  omega

theorem price {n s q e m L : ℕ}
    (length : n ≤ 12 * s + 6) (scale : s + 2 ≤ 2 ^ L)
    (cost : 2 ^ q ≤ n) (edges : e ≤ n) (free : m ≤ n) :
    e + voteCost m (s + 2) q + 2 ≤ 2 ^ (2 * (64 * L)) := by
  let z := 2 ^ L
  have sz : s + 2 ≤ z := scale
  have hz : 2 ≤ z := by omega
  have grow (i j : ℕ) (h : i ≤ j) : z ^ i ≤ z ^ j :=
    Nat.pow_le_pow_right (by omega) h
  have twice (i : ℕ) : 2 * z^i ≤ z^(i+1) := by
    rw [pow_succ, mul_comm]
    exact Nat.mul_le_mul_left _ hz
  have z1 : z^1 = z := pow_one _
  have bound : n + 1 ≤ z^5 := by
    have h := Nat.mul_le_mul_right z (Nat.pow_le_pow_left hz 4)
    rw [← pow_succ] at h
    norm_num at h
    omega
  let J := trials m 2 * 2^q
  have trialsBound : trials m 2 ≤ z^15 := by
    have h := Nat.mul_le_mul (Nat.pow_le_pow_left hz 10)
      (show m+1 ≤ z^5 by omega)
    rw [← pow_add] at h
    unfold trials
    norm_num at h ⊢
    omega
  have hJ : J ≤ z^20 := by
    have h := Nat.mul_le_mul trialsBound (cost.trans (show n ≤ z^5 by omega))
    rw [← pow_add] at h
    exact h
  have hJ1 : J+1 ≤ z^21 := by
    have h : 2*z^20 ≤ z^21 := twice 20
    have u := grow 1 20 (by decide)
    omega
  have hq := Nat.lt_two_pow_self (n := q)
  have extra : s + 2 + q + 1 ≤ z^6 := by
    have h : 2*z^5 ≤ z^6 := twice 5
    have u := grow 1 5 (by decide)
    omega
  have first : J * (s + 2 + q + 1) ≤ z^26 := by
    have h := Nat.mul_le_mul hJ extra
    rw [← pow_add] at h
    exact h
  have second : 40 * (J+1)^3 ≤ z^69 := by
    have h40 : 40 ≤ z^6 := by
      exact le_trans (by decide : 40 ≤ 2^6) (Nat.pow_le_pow_left hz 6)
    have h := Nat.mul_le_mul h40 (Nat.pow_le_pow_left hJ1 3)
    rw [← pow_mul z 21 3, ← pow_add] at h
    exact h
  have full : 2 ^ (2 * (64 * L)) = z^128 := by
    dsimp [z]
    rw [← pow_mul]
    congr 1
    omega
  rw [full]
  change e + (J * (s + 2 + q + 1) + 40 * (J + 1)^3 + 4 + 2) + 2 ≤ _
  have h₁ := grow 5 69 (by decide)
  have h₂ := grow 26 69 (by decide)
  have h₃ : 2*z^69 ≤ z^70 := twice 69
  have h₄ : 2*z^70 ≤ z^71 := twice 70
  have h₅ := grow 71 128 (by decide)
  have h₆ := grow 3 69 (by decide)
  have h₇ : 8 ≤ z^3 := Nat.pow_le_pow_left hz 3
  omega

def copies (q : ℕ) := 6 * (2^q - 1) + 1

/-- It suffices to supply the stock at the one scale selected by the size cap.
Hardness charges the edge coordinates and the two Boolean constants. -/
def Stock {n : ℕ} (F : BooleanFunction n) (lo D q v : ℕ) : Prop :=
  ∃ (e : ℕ) (g : BooleanFunction e) (ρ : Fin n → Fin (copies q * e) ⊕ Bool),
    copies q * e ≤ n ∧ 2^q ≤ n ∧
    (∀ x, lo ≤ weight (substitute ρ x) ∧ weight (substitute ρ x) < lo + D) ∧
    (∀ x, F (substitute ρ x) = true ↔
      ∀ j : Fin (copies q), g (fun k => x (finProdFinEquiv (j, k))) = true) ∧
    g (fun _ => true) = true ∧
    ∀ r, IsTest r g → 2 ^ (2 * v) < e + r + 2

theorem all_budgets {n lo D q s L A : ℕ} {F : BooleanFunction n}
    (length : n ≤ 12 * s + 6) (scale : s + 2 ≤ 2^L)
    (stock : A * copies q * (64 * L) < D → Stock F lo D q (64 * L))
    {ι : Type*} [Fintype ι] (p : StdSimplex ℝ ι) (C : ι → Circuit signature n 1)
    (size : ∀ i, (C i).size ≤ s) (neg : ∀ i, (C i).program.cost notCost ≤ q)
    (good : ∀ x, lo ≤ weight x → weight x < lo + D →
      (2 : ℝ) / 3 ≤ ∑ j, p.weights j *
        ((decide ((C j).eval interpretation x 0 = F x)).toNat : ℝ)) :
    D ≤ A * copies q * (64 * L) := by
  by_contra! h
  obtain ⟨e, g, ρ, free, cost, inside, blocks, one, hard⟩ := stock h
  have edges : e ≤ n := (Nat.le_mul_of_pos_left e (by unfold copies; omega)).trans free
  have no : ¬ IsTest (voteCost (copies q * e) (s + 2) q) g := by
    intro test
    exact (not_lt_of_ge (price length scale cost edges free)) (hard _ test)
  have bad := bound_in_band ρ inside blocks one no p C size neg good
  unfold copies at bad
  omega

#print axioms seed_cost
#print axioms price
#print axioms all_budgets

end Cslib.Circuits.Boolean.Host
