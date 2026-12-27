import Forced

/- Partial assignments are represented by total words read only on the
   indicated finite domain. We formalize the consistency implication
   given nesting and mobility of the possible exceptional vertex. -/
namespace Moving

open Remote

variable {V E : Type}
abbrev Assignment (E : Type) := E → Bit

def agrees (I : Finset E) (a b : Assignment E) : Prop :=
  ∀ e ∈ I, a e = b e

variable (star : V → Finset E) (enabled : V → Assignment E → Prop) (w : Nat)

structure Family (F : Finset E → Assignment E → Prop) : Prop where
  localOK : ∀ I, I.card ≤ w → ∀ a, F I a →
    ∀ u, star u ⊆ I → enabled u a
  restrict : ∀ I J : Finset E, J.card ≤ w → I ⊆ J → ∀ a, F J a → F I a
  extend : ∀ I J : Finset E, J.card ≤ w → I ⊆ J →
    ∀ a, F I a → ∃ b, F J b ∧ agrees I a b

def survives (u : V) (a : Assignment E) : Prop :=
  enabled u a ∧ ∃ F, Family star enabled w F ∧
    ∃ b, F (star u) b ∧ agrees (star u) a b

variable (big : Finset E → V → Prop) (near : V → Assignment E → Prop)

structure Mobility : Prop where
  inhabit : ∀ I : Finset E, I.card ≤ w → ∃ z, big I z
  realize : ∀ z, (∃ I : Finset E, I.card ≤ w ∧ big I z) → ∃ a, near z a
  nested : ∀ I J : Finset E, J.card ≤ w → I ⊆ J → ∀ z, big J z → big I z
  misses : ∀ I : Finset E, I.card ≤ w → ∀ z, big I z → ¬ star z ⊆ I
  good : ∀ z a, near z a → ∀ u, u ≠ z → enabled u a
  move : ∀ I : Finset E, I.card ≤ w → ∀ z z', big I z → big I z' →
    ∀ a, near z a → ∃ b, near z' b ∧ agrees I a b

def movingSet (I : Finset E) (a : Assignment E) : Prop :=
  ∃ z, big I z ∧ near z a

theorem family_of_mobility (h : Mobility star enabled w big near) :
    Family star enabled w (movingSet big near) := by
  constructor
  · rintro I hi a ⟨z, hz, ha⟩ u hu
    apply h.good z a ha u
    intro heq
    subst u
    exact h.misses I hi z hz hu
  · rintro I J hj hij a ⟨z, hz, ha⟩
    exact ⟨z, h.nested I J hj hij z hz, ha⟩
  · rintro I J hj hij a ⟨z, hz, ha⟩
    obtain ⟨z', hz'⟩ := h.inhabit J hj
    have hi := Nat.le_trans (Finset.card_le_card hij) hj
    obtain ⟨b, hb, hagree⟩ := h.move I hi z z' hz (h.nested I J hj hij z' hz') a ha
    exact ⟨b, ⟨z', hz', hb⟩, hagree⟩

theorem retained (h : Mobility star enabled w big near) (z : V)
    (robust : ∀ u, u ≠ z → big (star u) z)
    (a : Assignment E) (ha : near z a) :
    ∀ u, u ≠ z → survives star enabled w u a := by
  intro u hne
  exact ⟨h.good z a ha u hne, movingSet big near,
    family_of_mobility star enabled w big near h, a,
    ⟨z, robust u hne, ha⟩, fun _ _ => rfl⟩

theorem required [DecidableEq V] [Fintype E]
    (h : Mobility star enabled w big near) (Q : Finset V)
    (avail : ∀ z ∈ Q, big ∅ z)
    (robust : ∀ z ∈ Q, ∀ u, u ≠ z → big (star u) z)
    (left right : E → V) (s : E → Bit) (r : V → Bit)
    (hc : covers left right (survives star enabled w) s r)
    (S : Finset V) (hs : sealed left right s S) (odd : ∑ u ∈ S, r u = 1) :
    Q ⊆ S := by
  apply all_sites left right (survives star enabled w) s r hc S hs odd Q
  intro z hz
  obtain ⟨a, ha⟩ := h.realize z ⟨∅, by simp, avail z hz⟩
  exact ⟨a, retained star enabled w big near h z (robust z hz) a ha⟩

#print axioms family_of_mobility
#print axioms retained
#print axioms required

end Moving
