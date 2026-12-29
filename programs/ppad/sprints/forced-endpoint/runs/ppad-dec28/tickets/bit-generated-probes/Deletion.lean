import Mathlib.Data.Finset.Card

/- At one field and one target pattern, ok i means that its singleton
   test matches. The base is held fixed throughout an active chain.
   Only nonempty supports have actual printed addresses. -/
namespace Deletion
variable {I : Type} [DecidableEq I] (ok : I → Prop)

def valid (r : ℕ) (U : Finset I) : Prop :=
  U.card ≤ r ∧ ∀ j ∈ U, ok j

def readPair (a : Finset I → Prop) (U : Finset I) (i : I) : Prop :=
  a {i} ∧ a (U.erase i)

def wave : ℕ → Finset I → Prop
  | 0 => valid ok 1
  | t+1 => fun U => if U.card ≤ 1 then valid ok 1 U
                    else ∀ i ∈ U, readPair (wave t) U i

theorem remove (r : ℕ) (pos : 1 ≤ r) {U : Finset I} {i : I} (hi : i ∈ U) :
    readPair (valid ok r) U i ↔ valid ok (r+1) U := by
  unfold readPair valid
  rw [Finset.card_singleton, Finset.card_erase_of_mem hi]
  constructor
  · rintro ⟨⟨_, v⟩, ⟨bound, w⟩⟩
    refine ⟨by omega, fun j hj => ?_⟩
    by_cases h : j = i
    · exact v _ (Finset.mem_singleton.mpr h)
    · exact w _ (Finset.mem_erase.mpr ⟨h, hj⟩)
  · rintro ⟨bound, v⟩
    refine ⟨⟨pos, ?_⟩, ⟨by omega, ?_⟩⟩
    · intro j hj
      exact v j ((Finset.mem_singleton.mp hj).symm ▸ hi)
    · exact fun j hj => v j (Finset.mem_erase.mp hj).2

theorem invariant (t : ℕ) : wave ok t = valid ok (t+1) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    funext U
    apply propext
    simp only [wave, ih]
    split
    · unfold valid
      have : U.card ≤ t+1+1 := by omega
      simp_all only [true_and]
    · have live : U.Nonempty := Finset.card_pos.mp (by omega)
      obtain ⟨i, hi⟩ := live
      constructor
      · exact fun h => (remove ok _ (by omega) hi).mp (h i hi)
      · exact fun h j hj => (remove ok _ (by omega) hj).mpr h

theorem twoReads (t : ℕ) {U : Finset I} (many : 1 < U.card)
    {i : I} (hi : i ∈ U) :
    (U.erase i).Nonempty ∧ (readPair (wave ok t) U i ↔ wave ok (t+1) U) := by
  refine ⟨Finset.card_pos.mp ?_, ?_⟩
  · rw [Finset.card_erase_of_mem hi]
    omega
  · rw [invariant, invariant]
    exact remove ok _ (by omega) hi

theorem noSplice (t : ℕ) {U : Finset I} (many : 1 < U.card)
    {i j : I} (hi : i ∈ U) (hj : j ∈ U)
    (h1 : readPair (wave ok t) U i) (h0 : ¬readPair (wave ok t) U j) : False :=
  h0 ((twoReads ok t many hj).2.mpr ((twoReads ok t many hi).2.mp h1))

/-- A partial base value may be missing. A live support admits at most
    one accepting assignment, even late in the chain. -/
theorem unique {A : Type} (value : I → Option A) (t : ℕ) (U : Finset I)
    (f g : I → A)
    (h : wave (fun i => value i = some (f i)) t U)
    (k : wave (fun i => value i = some (g i)) t U) :
    ∀ i ∈ U, f i = g i := by
  rw [invariant] at h k
  exact fun i hi => Option.some.inj ((h.2 i hi).symm.trans (k.2 i hi))

#print axioms remove
#print axioms invariant
#print axioms twoReads
#print axioms noSplice
#print axioms unique
end Deletion
