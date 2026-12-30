import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConditionalMasks
open Finset

variable {t N : ℕ}
abbrev Bank (t N : ℕ) := Fin t × Fin N
abbrev Table (t N : ℕ) := Finset (Finset (Bank t N))

def Increasing (F : Table t N) : Prop :=
  ∀ u ∈ F, ∀ (i : Fin t) (a b : Fin N), a ≤ b → (i,a) ∈ u → (i,b) ∈ u

def Transversal (s : Finset (Bank t N)) : Prop :=
  ∀ (i : Fin t) (a b : Fin N), (i,a) ∈ s → (i,b) ∈ s → a = b

/-- A row cannot be tested at two different levels in a shattered set. -/
theorem noTwo {F : Table t N} {s : Finset (Bank t N)} (h : Increasing F)
    (sh : F.Shatters s) : Transversal s := by
  have step : ∀ (i : Fin t) (a b : Fin N), a ≤ b → (i,a) ∈ s → (i,b) ∈ s → a = b := by
    intro i a b hab ha hb
    obtain ⟨u, hu, hu'⟩ := sh.exists_inter_eq_singleton ha
    have haa : (i,a) ∈ s ∩ u := by rw [hu']; simp
    have hbb : (i,b) ∈ s ∩ u := mem_inter.mpr ⟨hb, h u hu i a b hab (mem_inter.mp haa).2⟩
    rw [hu'] at hbb
    exact (congrArg Prod.snd (mem_singleton.mp hbb)).symm
  intro i a b ha hb
  rcases le_total a b with hab|hba
  · exact step i a b hab ha hb
  · exact (step i b a hba hb ha).symm

/-- All queried positions of a transversal can be tested at one word. -/
theorem extend [NeZero N] {s : Finset (Bank t N)} (hs : Transversal s) :
    ∃ q : Fin t → Fin N, ∀ i a, (i,a) ∈ s → q i = a := by
  classical
  have ex : ∀ i : Fin t, ∃ b : Fin N, ∀ a, (i,a) ∈ s → b = a := by
    intro i
    by_cases p : ∃ a, (i,a) ∈ s
    · obtain ⟨a,ha⟩ := p
      exact ⟨a, fun b hb => hs i a b ha hb⟩
    · exact ⟨0, fun a ha => (p ⟨a,ha⟩).elim⟩
  exact ⟨fun i => (ex i).choose, fun i => (ex i).choose_spec⟩

/-- An answer list for every full query bounds all its restrictions. -/
theorem traceBound [NeZero N] {F : Table t N} {s : Finset (Bank t N)}
    (hs : Transversal s) {m : ℕ}
    (cap : ∀ q : Fin t → Fin N,
      (F.image (fun u => univ.filter (fun i => (i,q i) ∈ u))).card ≤ m) :
    (F.image (fun u => s ∩ u)).card ≤ m := by
  obtain ⟨q,hq⟩ := extend hs
  let read := fun u : Finset (Bank t N) => univ.filter (fun i => (i,q i) ∈ u)
  let restrict := fun a : Finset (Fin t) => s.filter (fun v => v.1 ∈ a)
  have eq : F.image (fun u => s ∩ u) = (F.image read).image restrict := by
    rw [image_image]
    apply image_congr
    intro u _
    ext v
    obtain ⟨i,a⟩ := v
    by_cases ha : (i,a) ∈ s
    · simp [restrict, read, ha, hq i a ha]
    · simp [restrict, ha]
  rw [eq]
  exact card_image_le.trans (cap q)

/-- The combinatorial reduction to counting small transversals. -/
theorem packed [NeZero N] (F : Table t N) (d : ℕ) (h : Increasing F)
    (cap : ∀ q : Fin t → Fin N,
      (F.image (fun u => univ.filter (fun i => (i,q i) ∈ u))).card < 2^(d+1))
    (C : Table t N)
    (covers : ∀ s, Transversal s → s.card ≤ d → s ∈ C) : F.card ≤ C.card := by
  refine (card_le_card_shatterer F).trans (card_le_card ?_)
  intro s hs
  have sh := mem_shatterer.mp hs
  have tr := noTwo h sh
  apply covers s tr
  have a := traceBound tr (m := 2^(d+1)-1) (F:=F) (fun q => Nat.le_sub_one_of_lt (cap q))
  rw [shatters_iff.mp sh, card_powerset] at a
  by_contra hn
  have b : d+1 ≤ s.card := by omega
  have c : (2:ℕ)^(d+1) ≤ 2^s.card := Nat.pow_le_pow_right (by decide) b
  have pos : 0 < (2:ℕ)^(d+1) := pow_pos (by decide) _
  omega

/-- An odd coefficient gives a unique binary answer with unit margin. -/
theorem digit (q a : ℤ) :
    (q ≥ a → 1 ≤ 2*q+1-2*a) ∧ (q < a → 2*q+1-2*a ≤ -1) := by omega

/-- No switch of the added summand can hide a lost target unit. -/
theorem loss (target best added bestAdded : ℝ)
    (wrong : target + 1 ≤ best) (opt : added ≤ bestAdded) :
    1 ≤ best + bestAdded - (target + added) := by linarith

/-- Opposite labels conflict under the same zero mask. -/
theorem positive (price loading : ℝ) (h₁ : 0 < price) (h₂ : 0 < loading) :
    0 < price * loading := mul_pos h₁ h₂

end ConditionalMasks
