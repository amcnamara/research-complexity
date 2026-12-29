import Std

/-! Exact matching supports and a certificate consequence of covering the
unpromised cases. No algorithm for finding a certificate is assumed. -/
namespace Intersection

section Matching

variable {α : Type}
abbrev Word (α : Type) := α × Bool × Bool

def root (z : α) : Word α := (z, false, false)
def S (x : Word α) : Word α := (x.1, x.2.1, true)
def P (x : Word α) : Word α := (x.1, x.2.1, false)

theorem valid (z : α) :
    P (root z) = root z ∧ S (root z) ≠ root z ∧ P (S (root z)) = root z := by
  simp [S, P, root]

def Answer (z : α) (x : Word α) : Prop :=
  x ≠ root z ∧ ¬ (P (S x) = x ↔ S (P x) = x)

theorem all_but_root (z : α) (x : Word α) : Answer z x ↔ x ≠ root z := by
  rcases x with ⟨v, a, b⟩
  cases b <;> simp [Answer, P, S]

def label (u : α → Bool) (c : Bool) (x : Word α) : Bool :=
  if x.2.1 && u x.1 then !c else c

def Has (z : α) (u : α → Bool) (c b : Bool) : Prop :=
  ∃ x, Answer z x ∧ label u c x = b

theorem has_iff (z : α) (u : α → Bool) (c b : Bool) :
    Has z u c b ↔ b = c ∨ ∃ v, u v = true := by
  constructor
  · rintro ⟨x, _, rfl⟩
    by_cases hu : u x.1 = true
    · exact Or.inr ⟨_, hu⟩
    · exact Or.inl (by simp [label, Bool.eq_false_iff.mpr hu])
  · rintro (rfl | ⟨v, hv⟩)
    · exact ⟨(z, false, true), (all_but_root ..).mpr (by simp [root]), by simp [label]⟩
    · by_cases h : b = c
      · exact ⟨(z, false, true), (all_but_root ..).mpr (by simp [root]), by simp [label, h]⟩
      · refine ⟨(v, true, false), (all_but_root ..).mpr (by simp [root]), ?_⟩
        cases b <;> cases c <;> simp_all [label]

theorem common {β : Type} (z : α) (w : β) (u : α → Bool) (v : β → Bool) (b : Bool) :
    (Has z u false b ∧ Has w v true b) ↔
      (if b then ∃ x, u x = true else ∃ y, v y = true) := by
  cases b <;> simp [has_iff]

end Matching

section Certificates

variable {α W : Type} (child : α → Bool → α) (test : α → Prop)
  (ok : Nat → α → Bool → W → Prop)

def Live : Nat → α → Prop
  | 0, x => test x
  | n + 1, x => Live n (child x false) ∨ Live n (child x true)

-- The certificate includes one legal bit and its witness at each internal
-- node, followed by a false leaf. Witnesses need not be unique.
def Reject : Nat → α → Prop
  | 0, x => ¬ test x
  | n + 1, x => ∃ b w, ok n x b w ∧ Reject n (child x b)

def Covers : Prop := ∀ n x, ∃ b w, ok n x b w

def Forced : Prop :=
  ∀ n x b w, ok n x b w →
    Live child test n (child x (!b)) → ¬ Live child test n (child x b) → False

theorem reject_iff (total : Covers ok) (legal : Forced child test ok)
    (n : Nat) (x : α) : Reject child test ok n x ↔ ¬ Live child test n x := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    rw [Reject, Live]
    constructor
    · rintro ⟨b, w, hw, hrest⟩ h
      have dead := (ih _).mp hrest
      have other : Live child test n (child x (!b)) := by
        cases b
        · exact h.resolve_left dead
        · exact h.resolve_right dead
      exact legal n x b w hw other dead
    · intro h
      obtain ⟨b, w, hw⟩ := total n x
      refine ⟨b, w, hw, (ih _).mpr ?_⟩
      cases b
      · exact fun f => h (Or.inl f)
      · exact fun f => h (Or.inr f)

end Certificates


section Signs
open Classical

variable {α W : Type} (child : α → Bool → α) (test : α → Prop)
  (ok : Nat → α → Bool → W → Prop) (wt : Nat → α → Bool → Int)

noncomputable def RejectMass : Nat → α → Int
  | 0, x => if test x then 0 else 1
  | n + 1, x =>
      wt n x false * RejectMass n (child x false) +
      wt n x true * RejectMass n (child x true)

theorem exact_mass (legal : Forced child test ok)
    (norm : ∀ n x, wt n x false + wt n x true = 1)
    (support : ∀ n x b, wt n x b ≠ 0 → ∃ w, ok n x b w)
    (n : Nat) (x : α) :
    RejectMass child test wt n x = if Live child test n x then 0 else 1 := by
  induction n generalizing x with
  | zero => simp [Live, RejectMass]
  | succ n ih =>
    rw [RejectMass, ih, ih]
    by_cases l : Live child test n (child x false)
    · by_cases r : Live child test n (child x true)
      · simp [Live, l, r]
      · have hz : wt n x true = 0 := by
          apply Classical.byContradiction
          intro h
          obtain ⟨w, hw⟩ := support n x true h
          exact legal n x true w hw l r
        simp [Live, l, hz]
    · by_cases r : Live child test n (child x true)
      · have hz : wt n x false = 0 := by
          apply Classical.byContradiction
          intro h
          obtain ⟨w, hw⟩ := support n x false h
          exact legal n x false w hw r l
        simp [Live, r, hz]
      · simp [Live, l, r, norm]

end Signs

#print axioms exact_mass
#print axioms valid
#print axioms all_but_root
#print axioms common
#print axioms reject_iff
end Intersection
