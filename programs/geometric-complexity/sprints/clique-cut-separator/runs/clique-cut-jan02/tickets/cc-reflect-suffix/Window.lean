import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixWindow
open Finset

/-- The whole omitted column strip is forced in every copy whose rows
are absent from a spanning list of the error. -/
theorem strip {I J K : Type*} [DecidableEq K] (X : Finset K)
    (s : Finset I) (r : I → K) (c : J → K) (E : I → J → ℝ)
    (a : I → I → ℝ) (rows : ∀ i j, E i j = ∑ k ∈ s, a i k * E k j)
    (cross : ∀ i j, r i ≠ c j → E i j = 0) (few : s.card < X.card) :
    ∃ b ∈ X, ∀ j, c j = b → ∀ i, E i j = 0 := by
  have small : (s.image r).card < X.card := lt_of_le_of_lt card_image_le few
  have ex : ∃ b ∈ X, b ∉ s.image r := by
    by_contra no
    have sub : X ⊆ s.image r := fun b hb => by
      by_contra hn
      exact no ⟨b, hb, hn⟩
    exact (not_le.mpr small) (card_le_card sub)
  obtain ⟨b, hb, out⟩ := ex
  refine ⟨b, hb, fun j hj i => ?_⟩
  rw [rows i j]
  refine sum_eq_zero fun k hk => ?_
  have h : r k ≠ c j := fun eq => out (mem_image.mpr ⟨k, hk, eq.trans hj⟩)
  rw [cross k j h, mul_zero]

/-- Center each signed basis product using two nonnegative ones. -/
theorem repair (x y η : ℝ) (hx : -1 ≤ x) (hx' : x ≤ 1)
    (hy : -η ≤ y) (hy' : y ≤ η) :
    0 ≤ (1+x)/2 ∧ 0 ≤ η-y ∧ 0 ≤ (1-x)/2 ∧ 0 ≤ η+y ∧
    (1+x)/2*(η-y)+(1-x)/2*(η+y) = η-x*y := by
  refine ⟨by linarith, by linarith, by linarith, by linarith, ?_⟩
  ring

/-- Exact output after correcting all factors, including padding with zero. -/
theorem recover {I : Type*} (s : Finset I) (a b : I → ℝ) (p d e η : ℝ)
    (h : p - (d-e) = ∑ i ∈ s, a i * b i) (price : s.card*η = e/2) :
    p + ∑ i ∈ s, (η-a i*b i) = d-e/2 := by
  rw [sum_sub_distrib, sum_const, nsmul_eq_mul, price, ← h]
  ring

/-- The old four modes after choosing the designated pads. -/
theorem words (z m h : ℝ) (s t : Bool) :
    let a : ℝ := if s then 1 else 0
    let b : ℝ := if t then 1 else 0
    let c := a+1-b
    z+(c-1)*h+((c-1)*(c-2)/2)*m = z+(a-b)*h+b*(1-a)*m := by
  cases s <;> cases t <;> simp only [Bool.false_eq_true, if_false, if_true] <;> ring

#print axioms strip
#print axioms repair
#print axioms recover
#print axioms words
end SuffixWindow
