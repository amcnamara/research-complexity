import Mathlib.Tactic

/-!
The guard is checked *after* combining incoming bits, before the new
rank bound is known. For a fixed labelling it only observes presences.
The witnesses for different names may be unrelated.
-/
namespace ImageReview
abbrev Bit := ZMod 2
abbrev Word (n : ℕ) := Fin n → Bit

def unitVec {r : ℕ} (i : Fin r) : Word r :=
  fun j => if i = j then 1 else 0

variable {X : Type*} [AddCommGroup X] [Module Bit X]
  {r d : ℕ}

theorem hitUnits (A : X →ₗ[Bit] Word r)
    (hit : ∀ i, ∃ x, A x = unitVec i) : Function.Surjective A := by
  choose x hx using hit
  intro y
  refine ⟨∑ i, y i • x i, ?_⟩
  rw [map_sum]
  simp_rw [map_smul, hx]
  ext i
  simp [Finset.sum_apply, Pi.smul_apply, unitVec]

variable {J N L : Type*} {target : N → Word r}
  {op : J → (X × Word d) →ₗ[Bit] Word r}
  {flag : J → N → L → Prop}

def covers (flags : J → N → L → Prop) : Prop :=
  ∃ j, ∀ n, ∃ l, flags j n l

/-- In particular the fixed label map in the test need not be injective.
    All names have to use the same j. -/
theorem rankCap [Fintype X] {s : ℕ} (card : Fintype.card X = 2 ^ s)
    (names : ∀ i, ∃ n, target n = unitVec i)
    (upper : ∀ j n l, flag j n l → ∃ x, op j x = target n)
    (passed : covers flag) : r ≤ s + d := by
  obtain ⟨j,present⟩ := passed
  have onto : Function.Surjective (op j) := by
    apply hitUnits
    intro i
    obtain ⟨n,hn⟩ := names i
    obtain ⟨l,hl⟩ := present n
    rw [← hn]
    exact upper j n l hl
  have count := Fintype.card_le_of_surjective _ onto
  simp only [Word, Fintype.card_prod, card, Fintype.card_fun, Fintype.card_fin,
    Bit, ZMod.card, ← pow_add] at count
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp count

theorem trueGuard (j : J) (onto : Function.Surjective (op j))
    (recorded : ∀ n x, op j x = target n → ∃ l, flag j n l) : covers flag := by
  refine ⟨j, fun n => ?_⟩
  obtain ⟨x,hx⟩ := onto (target n)
  exact recorded n x hx

#print axioms hitUnits
#print axioms rankCap
#print axioms trueGuard
end ImageReview
