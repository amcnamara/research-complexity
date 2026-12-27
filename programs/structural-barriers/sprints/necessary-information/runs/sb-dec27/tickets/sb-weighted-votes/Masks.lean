/-! The reader for the weighted repair lemma.
    Families are the nonempty masks after discarding padding.
    S is the full mask of the true question. It is absent from
    the reader's inputs. -/
namespace WeightedMasks

variable {P : Type}

def ConstOn (test : P → Bool) (mask : P → Prop) (b : Bool) : Prop :=
  ∀ p, mask p → test p = b

def Offered (family : (P → Prop) → Prop) (test : P → Bool) (b : Bool) : Prop :=
  ∃ m, family m ∧ ConstOn test m b

noncomputable def read (full rect : (P → Prop) → Prop) (test : P → Bool) : Bool := by
  classical
  exact if Offered full test true then true
        else if Offered full test false then false
        else decide (Offered rect test true)

theorem same {test : P → Bool} {u v : P → Prop} {a b : Bool}
    (hu : ConstOn test u a) (hv : ConstOn test v b)
    (hit : ∃ p, u p ∧ v p) : a = b := by
  obtain ⟨p, hp, hq⟩ := hit
  exact (hu p hp).symm.trans (hv p hq)

theorem correct (full rect : (P → Prop) → Prop) (test : P → Bool)
    (S : P → Prop) (b : Bool)
    (truth : ConstOn test S b)
    (agree : ∀ u, full u → ∃ p, u p ∧ S p)
    (covered : ∃ u, rect u ∧ ∀ p, u p → S p)
    (override : ∀ u, rect u → (¬ ∃ p, u p ∧ S p) → full S) :
    read full rect test = b := by
  classical
  have safe : ∀ a, Offered full test a → a = b := by
    rintro a ⟨u, fu, hu⟩
    exact same hu truth (agree u fu)
  unfold read
  split
  · exact safe _ (by assumption)
  split
  · exact safe _ (by assumption)
  rename_i htrue hfalse
  have missing : ¬full S := by
    intro hs
    have ho : Offered full test b := ⟨S, hs, truth⟩
    cases b
    · exact hfalse ho
    · exact htrue ho
  have good : ∀ a, Offered rect test a → a = b := by
    rintro a ⟨u, ru, hu⟩
    apply same hu truth
    exact Classical.byContradiction fun none => missing (override u ru none)
  have offered : Offered rect test b := by
    obtain ⟨u, ru, sub⟩ := covered
    exact ⟨u, ru, fun p hp => truth p (sub p hp)⟩
  cases b
  · exact decide_eq_false (fun h => Bool.false_ne_true (good true h).symm)
  · exact decide_eq_true offered

#print axioms correct

end WeightedMasks
