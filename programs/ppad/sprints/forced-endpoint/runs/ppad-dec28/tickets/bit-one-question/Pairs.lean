import Mathlib.Tactic.Tauto

/- Pointwise set identities. No computability or separation assumption
is made by Lean. A and B are respectively the forced and correction sides. -/
namespace Pairs

def Partition (A B : Bool → Prop) (v : Bool) : Prop :=
  (∀ b, (A b ∨ B b) ↔ v = b) ∧ (∀ b, A b → ¬B b)

def Forced (R C : Bool → Prop) (i : Bool) :=
  ¬R (!i) ∧ ¬C false ∧ ¬C true

theorem levels (R C : Bool → Prop) (v : Bool)
    (yes : ∀ i, C i → v = i)
    (bare : ¬C false → ¬C true → ∀ i, R i → v = i)
    (existsR : ∃ i, R i) :
    Partition (Forced R C) C v := by
  unfold Partition Forced
  obtain ⟨j,r⟩ := existsR
  cases j <;> cases v <;> simp [Bool.forall_bool] at * <;> tauto

theorem graphReply (A B : Bool → Prop) (v z : Bool)
    (p : Partition A B v) (allows : ∀ i, A i → z = i) :
    B (!z) ↔ v ≠ z := by
  unfold Partition at p
  cases z <;> cases v <;> simp [Bool.forall_bool] at * <;> tauto

def Hole (A : Bool → Prop) (i : Bool) := ¬A (!i)
def Fill (A B : Bool → Prop) (i : Bool) := A i ∧ A (!i) ∧ B (!i)

theorem differences (M N : Bool → Prop) (v : Bool)
    (total : ∀ b, (M b ∧ ¬N b) ↔ v = b) :
    Partition (Hole M) (Fill M N) v := by
  unfold Partition Hole Fill
  cases v <;> simp [Bool.forall_bool] at * <;> tauto

theorem difference (A B : Bool → Prop) (v b : Bool)
    (p : Partition A B v) :
    (¬A (!b) ∧ ¬B (!b)) ↔ v = b := by
  unfold Partition at p
  cases b <;> cases v <;> simp [Bool.forall_bool] at * <;> tauto

/-- The extra certificates X b may falsely claim the opposite forced
side. Guarding by the complement of that side removes those errors. -/
theorem transfer (A B X : Bool → Prop) (v d : Bool)
    (p : Partition A B v)
    (safe : ∀ b, X b → ¬ B (!b))
    (sep : ∀ b, A b → ¬ X b → d = b) :
    (B (!d) ∨ (X (!d) ∧ ¬A d)) ↔ v ≠ d := by
  unfold Partition at p
  cases d <;> cases v <;> simp [Bool.forall_bool] at * <;> tauto

/-- A completely redesigned one-question computation produces safe sets. -/
theorem necessary (A B : Bool → Prop) (v d : Bool) (J : Prop)
    (p : Partition A B v) (query : J ↔ v ≠ d) :
    let X := fun b => J ∧ d = !b
    (∀ b, X b → ¬ B (!b)) ∧ (∀ b, A b → ¬ X b → d = b) := by
  unfold Partition at p
  cases d <;> cases v <;> simp [Bool.forall_bool] at * <;> tauto

#print axioms levels
#print axioms graphReply
#print axioms differences
#print axioms difference
#print axioms transfer
#print axioms necessary
end Pairs
