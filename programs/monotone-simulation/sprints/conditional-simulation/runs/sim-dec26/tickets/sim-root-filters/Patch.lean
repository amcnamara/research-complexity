import Std

/- Count identities at tested pairs of a positive supplier. -/
namespace Patch

def farMode (m l q u j : Nat) : Prop := m ≤ q + u ∧ l ≤ j

def original (m r outI outQ deleted u : Nat) : Prop :=
  r < outQ ∧ 0 < outI ∧ m ≤ deleted + u

theorem truePair (m l q u j outI outQ deleted r : Nat)
    (sum : q + outQ + u = m) (far : r < outQ)
    (isI : Prop) (other : ¬isI → 0 < outI)
    (keep : ¬isI → deleted = q + outQ)
    (missing : isI → deleted + 1 = q + outQ) :
    ¬farMode m l q u j ∧ (original m r outI outQ deleted u ↔ ¬isI) := by
  unfold farMode original
  constructor
  · omega
  constructor
  · intro h yes
    have := missing yes
    omega
  · intro h
    have := keep h
    exact ⟨far, other h, by omega⟩

theorem falsePair (m l q u j outI outQ deleted r : Nat)
    (sum : q + outQ + u = m + r)
    (missing : deleted = q + outQ) :
    (original m r outI outQ deleted u ↔ r < outQ ∧ 0 < outI) ∧
    (farMode m l q u j ↔ outQ ≤ r ∧ l ≤ j) := by
  unfold farMode original
  omega

theorem noOverflow (l m s j : Nat) (ll : l ≤ m) (cap : j ≤ l+s) :
    j + (m-l) ≤ m+s := by omega

theorem sums (l m r s : Nat) (ll : l ≤ m) (gap : s+1=r) :
    l + (m-l) = m ∧ l + (m-l+1) = m+1 ∧
    l+s+(m-l)=m+s ∧ l+s+(m-l+1)=m+r := by omega

/-- A minimal winner inside a closest completion must use all new points. -/
theorem essential {D : Type} (Q I B : D → Prop)
    (covered : ∀ x, I x → Q x ∨ B x)
    (minimal : ∀ B' : D → Prop, (∀ x, B' x → B x) →
      (∀ x, I x → Q x ∨ B' x) → ∀ x, B x → B' x) :
    ∀ x, B x → I x ∧ ¬Q x := by
  apply minimal (fun x => I x ∧ ¬Q x)
  · intro x hx
    exact (covered x hx.1).resolve_left hx.2
  · exact fun x h => (Classical.em (Q x)).imp_right (fun t => ⟨h,t⟩)

#print axioms truePair
#print axioms falsePair
#print axioms noOverflow
#print axioms sums
#print axioms essential
end Patch
