import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Field.ZMod
import Mathlib.FieldTheory.Finiteness
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SplitPrefix

open Module

abbrev F := ZMod 2

/-- Translate by any compatible positive witness. V is crossing consistency,
    U and Y the smaller and larger product of local directions. -/
theorem relative {E : Type*} [AddCommGroup E] [Module F E] [FiniteDimensional F E]
    (V U Y : Submodule F E) (inside : U ≤ Y) (d : ℕ)
    (loss : finrank F Y ≤ finrank F U + d) :
    Nat.card ↥(V ⊓ Y) ≤ Nat.card ↥(V ⊓ U) * 2^d := by
  have a := V.finrank_sup_add_finrank_inf_eq Y
  have b := V.finrank_sup_add_finrank_inf_eq U
  have c := Submodule.finrank_mono (sup_le_sup_left inside V)
  have q : Nat.card F = 2 := by rw [Nat.card_eq_fintype_card]; exact ZMod.card 2
  rw [Module.natCard_eq_pow_finrank (K := F) (V := ↥(V ⊓ Y)),
      Module.natCard_eq_pow_finrank (K := F) (V := ↥(V ⊓ U)),
      q, ← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by omega)

/-- A block of q samples at hit fraction at least 1/q at least halves the misses. -/
theorem half {a b q : ℕ} (pos : 0 < q) (rate : a ≤ b*q) (sub : b ≤ a) :
    2 * (a-b)^q ≤ a^q := by
  let u := a-b
  have step : ∀ n : ℕ, (1 ≤ n) → u^n + n*b*u^(n-1) ≤ a^n := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => simp [u, Nat.sub_add_cancel sub]
    | succ n hn ih =>
      have h : u^(n-1) * u = u^n := by rw [← pow_succ, Nat.sub_add_cancel hn]
      rw [pow_succ, pow_succ, Nat.add_sub_cancel]
      calc
        _ = (u^n + n*b*u^(n-1))*u + u^n*b := by
          rw [add_mul (u^n), mul_assoc (n*b), h]
          ring
        _ ≤ a^n*u + a^n*b := Nat.add_le_add (Nat.mul_le_mul_right _ ih)
          (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (Nat.sub_le a b) _))
        _ = a^n * a := by rw [← mul_add, show u + b = a from Nat.sub_add_cancel sub]
  have f : u^q ≤ q*b*u^(q-1) := by
    have z : u ≤ q*b := by rw [mul_comm]; exact (Nat.sub_le a b).trans rate
    have z' := Nat.mul_le_mul_right (u^(q-1)) z
    rwa [← pow_succ', Nat.sub_add_cancel pos] at z'
  rw [two_mul]
  exact (Nat.add_le_add_left f _).trans (step q pos)

/-- Some fixed list of qL witnesses hits every support. L can be any
    integer with fewer than 2^L different support labels. -/
theorem cover {X I : Type*} [Fintype X] [Nonempty X] [Fintype I]
    (A : I → Finset X) {q L : ℕ} (pos : 0 < q) (small : Fintype.card I < 2^L)
    (dense : ∀ i, Fintype.card X ≤ (A i).card*q) :
    ∃ y : Fin (q*L) → X, ∀ i, ∃ j, y j ∈ A i := by
  classical
  by_contra! h
  choose label misses using h
  let B := fun i => Fin (q*L) → {x : X // x ∉ A i}
  let f : (Fin (q*L) → X) → Σ i, B i :=
    fun y => ⟨label y, fun j => ⟨y j, misses y j⟩⟩
  let g : (Σ i, B i) → (Fin (q*L) → X) := fun z j => (z.2 j).val
  have inj : Function.Injective f := Function.LeftInverse.injective (g := g)
    (fun _ => rfl)
  have total := Fintype.card_le_of_injective f inj
  rw [Fintype.card_sigma, Fintype.card_fun, Fintype.card_fin] at total
  let a := Fintype.card X
  have bound (i : I) : 2^L * Fintype.card (B i) ≤ a^(q*L) := by
    have t := half pos (dense i) (Finset.card_le_univ (A i))
    change 2^L * Fintype.card (Fin (q*L) → {x : X // x ∉ A i}) ≤ _
    rw [Fintype.card_fun, Fintype.card_fin, Fintype.card_subtype_compl
      (fun x => x ∈ A i), Fintype.card_coe, pow_mul, pow_mul, ← mul_pow]
    exact Nat.pow_le_pow_left t _
  have bad : 2^L * a^(q*L) ≤ Fintype.card I * a^(q*L) := by
    apply (Nat.mul_le_mul_left (2^L) total).trans
    rw [Finset.mul_sum]
    simpa using Finset.sum_le_sum (s := Finset.univ) (fun i _ => bound i)
  exact (Nat.not_le.mpr (Nat.mul_lt_mul_of_pos_right small
    (pow_pos (show 0 < a from Fintype.card_pos) (q*L)))) bad

#print axioms relative
#print axioms half
#print axioms cover

/-- The minimizer of the word need not minimize rank. -/
theorem rounded (top witness next d : ℕ) (loss : witness + d < top)
    (least : next / 4 ≤ witness / 4) :
    next / 4 + (d+1)/4 ≤ top / 4 := by omega

/-- A bucket of width w has at most ceil(w/h) visits. -/
theorem visits {m h w : ℕ} (ph : 0 < h) (pw : 0 < w)
    (p : Fin m → ℕ) (sep : ∀ i l, i < l → p l + h ≤ p i) (b : ℕ) :
    (Finset.univ.filter (fun i => p i / w = b)).card ≤ 1 + (w-1)/h := by
  let slot i := (p i % w) / h
  have goes (i l : Fin m) (hi : p i / w = b) (hl : p l / w = b) (lt : i < l) :
      slot l < slot i := by
    have a := Nat.mod_add_div (p i) w
    have c := Nat.mod_add_div (p l) w
    rw [hi] at a
    rw [hl] at c
    have s := sep i l lt
    apply (Nat.le_div_iff_mul_le ph).mpr
    unfold slot
    rw [Nat.succ_mul]
    have r := Nat.div_mul_le_self (p l % w) h
    omega
  let t := Finset.range (1 + (w-1)/h)
  suffices (Finset.univ.filter (fun i => p i / w = b)).card ≤ t.card by
    simpa [t] using this
  apply Finset.card_le_card_of_injOn slot
  · intro i _
    have u : p i % w ≤ w-1 := by have := Nat.mod_lt (p i) pw; omega
    have le : slot i ≤ (w-1)/h := Nat.div_le_div_right u
    exact Finset.mem_range.mpr (by omega)
  · intro i hi l hl eq
    have a := (Finset.mem_filter.mp hi).2
    have c := (Finset.mem_filter.mp hl).2
    rcases lt_trichotomy i l with lt | same | gt
    · exact ((goes i l a c lt).ne eq.symm).elim
    · exact same
    · exact ((goes l i c a gt).ne eq).elim

/-- Prefix scores, after flattening, are controlled by the visit bound.
    n = 2^j and w = 2^(k-j). The sum on the right is n times the mean. -/
theorem weighted {m h w n : ℕ} (ph : 0 < h) (pw : 0 < w)
    (p : Fin m → ℕ) (sep : ∀ i l, i < l → p l + h ≤ p i)
    (len : ∀ i, p i < n * w) (g : ℕ → ℝ) (nn : ∀ b, 0 ≤ g b) :
    ∑ i, g (p i / w) ≤ ((1 + (w-1)/h : ℕ) : ℝ) * ∑ b ∈ Finset.range n, g b := by
  have mem : ∀ i ∈ Finset.univ, p i / w ∈ Finset.range n :=
    fun i _ => Finset.mem_range.mpr ((Nat.div_lt_iff_lt_mul pw).mpr (len i))
  rw [← Finset.sum_fiberwise_of_maps_to (g := fun i => p i / w) mem, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro b _
  let s := Finset.univ.filter (fun i => p i / w = b)
  calc
    _ = ∑ _i ∈ s, g b := Finset.sum_congr rfl fun i hi =>
      congrArg g (Finset.mem_filter.mp hi).2
    _ = (s.card : ℝ) * g b := by simp
    _ ≤ _ := mul_le_mul_of_nonneg_right
      (Nat.cast_le.mpr (visits ph pw p sep b)) (nn b)

#print axioms rounded
#print axioms visits
#print axioms weighted

end SplitPrefix
