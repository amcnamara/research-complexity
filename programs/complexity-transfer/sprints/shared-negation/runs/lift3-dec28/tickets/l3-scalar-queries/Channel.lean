import Mathlib.Data.Finset.Card

namespace ScalarQueries.Channel
open Finset

variable {I X L V : Type*}

def wins (pool : Finset I) (p : I → Prop) :=
  ∃ t : Finset I, t ⊆ pool ∧ pool.card < 2*t.card ∧ ∀ i ∈ t, p i

theorem intersect {pool : Finset I} {a b : I → Prop}
    (ha : wins pool a) (hb : wins pool b) : ∃ i, a i ∧ b i := by
  classical
  obtain ⟨s, hs, hsize, sa⟩ := ha
  obtain ⟨t, ht, tsize, tb⟩ := hb
  have count := card_union_add_card_inter s t
  have cap := card_le_card (union_subset hs ht)
  obtain ⟨i,hi⟩ := card_pos.mp (show 0 < (s ∩ t).card by omega)
  exact ⟨i, sa i (mem_inter.mp hi).1, tb i (mem_inter.mp hi).2⟩

/-- For a true path members are available. False counts need only
    the implication from an asserted flag. -/
def valid (required : Prop) (ideal got : L → V → Prop) :=
  (∀ l v, got l v → ideal l v) ∧ (required → ∀ l v, ideal l v → got l v)

def attach (pool : Finset I) (localRow : L → Prop) (arrive : I → L → V → Prop)
    (l : L) (v : V) :=
  localRow l ∧ wins pool (fun i => arrive i l v)

/-- A different reliable majority can be used for each channel. -/
theorem reattach {pool : Finset I} {ideal : L → V → Prop}
    {required : Prop} {arrive : I → L → V → Prop} {localRow : L → Prop}
    (edges : wins pool fun i => valid required ideal (arrive i))
    (localExact : required → ∀ l v, ideal l v → localRow l) :
    valid required ideal (attach pool localRow arrive) := by
  constructor
  · intro l v bit
    obtain ⟨_,h,hv⟩ := intersect edges bit.2
    exact h.1 l v hv
  · intro must l v hv
    obtain ⟨t,sub,large,h⟩ := edges
    exact ⟨localExact must l v hv, t, sub, large, fun i hi => (h i hi).2 must l v hv⟩

/-- Each physical transfer is allowed its own label space semantics at
    the start and end. Its premise only mentions the channel on this path. -/
theorem along {required : Prop} (pool : ℕ → Finset I) (good : ℕ → I → Prop)
    (ideal data : ℕ → I → L → V → Prop)
    (edge : ℕ → I → I → L → V → Prop)
    (present : ℕ → I → L → Prop)
    (majorities : ∀ t, wins (pool t) (good t))
    (start : ∀ i, good 0 i → valid required (ideal 0 i) (data 0 i))
    (change : ∀ t i j, good t i → good (t+1) j →
      valid required (ideal t i) (data t i) →
      valid required (ideal (t+1) j) (edge t j i))
    (live : ∀ t j, good (t+1) j → required → ∀ l v,
      ideal (t+1) j l v → present (t+1) j l)
    (step : ∀ t j, data (t+1) j = attach (pool t) (present (t+1) j) (edge t j))
    (k : ℕ) : ∀ i, good k i → valid required (ideal k i) (data k i) := by
  induction k with
  | zero => exact start
  | succ t ih =>
    intro j ok
    rw [step t j]
    refine reattach ?_ (live t j ok)
    obtain ⟨a,sub,large,h⟩ := majorities t
    exact ⟨a, sub, large, fun i hi => change t i j (h i hi) ok (ih i (h i hi))⟩

#print axioms intersect
#print axioms reattach
#print axioms along
end ScalarQueries.Channel
