import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod

namespace GrowingGap

abbrev Seed (k m : ℕ) := Fin k → Fin m

variable {W Mask Reads : Type} [Fintype Mask] [Fintype Reads]
variable {k b m L : ℕ}

/-- With all other inputs and the other seed fixed, a helper hit is
coded by a miss set, direct replies, a trial index and one symbol per segment.
Only on segments with an effective switch do we store a position. -/
theorem helperBound
    (S : Finset (W × Seed k m)) (fit : m ≤ b)
    (miss : W × Seed k m → Mask)
    (sw : Mask → Fin k → Bool)
    (pos : W × Seed k m → Fin k → Fin b)
    (reads : W × Seed k m → Reads)
    (slot : W × Seed k m → Fin L)
    (replay : ∀ x ∈ S, ∀ y ∈ S, miss x = miss y → reads x = reads y →
      slot x = slot y → (∀ i, sw (miss x) i = true → pos x i = pos y i) →
      x.1 = y.1 ∧ ∀ i, sw (miss x) i = true → x.2 i = y.2 i) :
    S.card ≤ Fintype.card Mask * (Fintype.card Reads * (L * b ^ k)) := by
  let data (x : W × Seed k m) : Fin k → Fin b :=
    fun i => if sw (miss x) i then pos x i else Fin.castLE fit (x.2 i)
  let code (z : ↥S) := (miss z.val, reads z.val, slot z.val, data z.val)
  have inj : Function.Injective code := by
    rintro ⟨x,hx⟩ ⟨y,hy⟩ eq
    simp only [code, Prod.mk.injEq] at eq
    obtain ⟨dm, dr, ds, dd⟩ := eq
    have whereAt : ∀ i, sw (miss x) i = true → pos x i = pos y i := by
      intro i hi
      simpa only [data, ← dm, hi, if_true] using congrFun dd i
    obtain ⟨word, rank⟩ := replay x hx y hy dm dr ds whereAt
    refine Subtype.ext (Prod.ext word (funext fun i => ?_))
    by_cases hi : sw (miss x) i = true
    · exact rank i hi
    · apply Fin.castLE_injective fit
      simpa only [data, ← dm, hi, if_false] using congrFun dd i
  simpa only [Fintype.card_coe, Fintype.card_prod, Fintype.card_fun, Fintype.card_fin]
    using Fintype.card_le_of_injective code inj

/-- Each missed segment is given an index in a small auxiliary vector.
Successful segments recover their rank directly from the word and trace. -/
theorem fillRanks {f : ℕ} (a b' : Seed k m) (unused : Fin k → Option (Fin f))
    (u v : Seed f m)
    (read : ∀ i j, unused i = some j → a i = u j ∧ b' i = v j)
    (known : ∀ i, unused i = none → a i = b' i) (same : u = v) : a = b' := by
  funext i
  cases h : unused i with
  | none => exact known i h
  | some j =>
    obtain ⟨ha,hb⟩ := read i j h
    exact ha.trans ((congrFun same j).trans hb.symm)

abbrev World (W : Type) (k r k' r' : ℕ) := W × Seed k r × Seed k' r'

/-- For first-role hits with no stop, fix both helper words. Count the
traces, listed slot and two short vectors of unrecovered ranks. -/
theorem firstBound {k' m' f f' q : ℕ}
    (S : Finset (World W k m k' m'))
    (trace : World W k m k' m' → Fin q → Bool)
    (slot : World W k m k' m' → Fin L)
    (u : World W k m k' m' → Seed f m)
    (v : World W k m k' m' → Seed f' m')
    (word : ∀ x ∈ S, ∀ y ∈ S, trace x = trace y → slot x = slot y → x.1 = y.1)
    (left : ∀ x ∈ S, ∀ y ∈ S, trace x = trace y → x.1 = y.1 → u x = u y → x.2.1 = y.2.1)
    (right : ∀ x ∈ S, ∀ y ∈ S, trace x = trace y → x.1 = y.1 → v x = v y → x.2.2 = y.2.2) :
    S.card ≤ 2 ^ q * (L * (m ^ f * m' ^ f')) := by
  let code (x : ↥S) := (trace x.val, slot x.val, u x.val, v x.val)
  have inj : Function.Injective code := by
    rintro ⟨x,hx⟩ ⟨y,hy⟩ eq
    simp only [code, Prod.mk.injEq] at eq
    obtain ⟨dt, ds, du, dv⟩ := eq
    have w := word x hx y hy dt ds
    exact Subtype.ext (Prod.ext w (Prod.ext (left x hx y hy dt w du) (right x hx y hy dt w dv)))
  simpa only [Seed, Fintype.card_coe, Fintype.card_prod, Fintype.card_fun, Fintype.card_fin,
    Fintype.card_bool] using Fintype.card_le_of_injective code inj

#print axioms helperBound
#print axioms fillRanks
#print axioms firstBound

end GrowingGap
