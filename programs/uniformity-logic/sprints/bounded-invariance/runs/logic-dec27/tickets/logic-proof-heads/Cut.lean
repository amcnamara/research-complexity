import Std

/- The state carries the controls, counters, work storage and any checks
   that inspect past output. No output tape can be read by a transition. -/
namespace HeadCut

structure Reader (S A : Type) where
  p : S → Nat
  q : S → Nat
  tick : S → A → A → List Bool → S → Prop

variable {S A : Type} {R : Reader S A} {x y : Nat → A}
  {s c t : S} {u v : List Bool}

inductive Trace (R : Reader S A) (x : Nat → A) : S → List Bool → S → Prop where
  | nil (s) : Trace R x s [] s
  | cons {s r t b rest} :
      R.tick s (x (R.p s)) (x (R.q s)) b r →
      R.p s ≤ R.p r → R.q s ≤ R.q r →
      Trace R x r rest t → Trace R x s (b ++ rest) t

theorem append (h : Trace R x s u c) (k : Trace R x c v t) :
    Trace R x s (u ++ v) t := by
  induction h with
  | nil => exact k
  | cons step hp hq _ ih =>
    rw [List.append_assoc]
    exact .cons step hp hq (ih k)

theorem progress (h : Trace R x s u t) : R.p s ≤ R.p t ∧ R.q s ≤ R.q t := by
  induction h with
  | nil => exact ⟨Nat.le_refl _, Nat.le_refl _⟩
  | cons _ hp hq _ ih => exact ⟨Nat.le_trans hp ih.1, Nat.le_trans hq ih.2⟩

theorem replay (h : Trace R x s u t)
    (agree : ∀ i, min (R.p s) (R.q s) ≤ i → i ≤ max (R.p t) (R.q t) → x i = y i) :
    Trace R y s u t := by
  induction h with
  | nil => exact .nil _
  | @cons s r t b rest step hp hq tail ih =>
    obtain ⟨_, _⟩ := progress tail
    rw [agree (R.p s) (by omega) (by omega), agree (R.q s) (by omega) (by omega)] at step
    exact .cons step hp hq (ih (fun i hl hu => agree i (by omega) hu))

def join (R : Reader S A) (c : S) (x y : Nat → A) (i : Nat) : A :=
  if i ≤ max (R.p c) (R.q c) then x i else y i

theorem splice (first : Trace R x s u c) (last : Trace R y c v t)
    (agree : ∀ i, min (R.p c) (R.q c) ≤ i → i ≤ max (R.p c) (R.q c) → x i = y i) :
    Trace R (join R c x y) s (u ++ v) t := by
  apply append (c := c)
  · apply replay first
    intro i _ h
    simp [join, h]
  · apply replay last
    intro i h _
    unfold join
    split
    · exact (agree _ h (by assumption)).symm
    · rfl

/- The value of a guarded CNF at the chosen index and shared bit. -/
def clash {I : Type} (a b : I → Bool) (i : I) (z : Bool) : Prop :=
  z = a i ∧ z ≠ b i

theorem guard {I : Type} (a b : I → Bool) :
    (∀ i z, ¬clash a b i z) ↔ a = b := by
  constructor
  · intro h
    funext i
    apply Decidable.byContradiction
    intro ne
    exact h i (a i) ⟨rfl, ne⟩
  · rintro rfl i z ⟨eq, ne⟩
    exact ne eq

theorem uniqueLabel {I : Type} (a b : I → Bool)
    (first : Trace R x s u c) (last : Trace R y c v t)
    (agree : ∀ i, min (R.p c) (R.q c) ≤ i → i ≤ max (R.p c) (R.q c) → x i = y i)
    (sound : ∀ word, Trace R word s (u ++ v) t → ∀ i z, ¬clash a b i z) :
    a = b := by
  exact (guard a b).mp (sound _ (splice first last agree))

theorem powerTransfer {g m M d e : Nat} (hd : 0 < d)
    (gap : g^d ≤ m) (size : m^e ≤ M^d) : g^e ≤ M := by
  have h := Nat.le_trans (Nat.pow_le_pow_left gap e) size
  rw [← Nat.pow_mul, Nat.mul_comm d e, Nat.pow_mul] at h
  apply Decidable.byContradiction
  intro ne
  have hlt := Nat.pow_lt_pow_left (Nat.lt_of_not_ge ne) (Nat.ne_of_gt hd)
  exact Nat.not_le_of_lt hlt h

#print axioms splice
#print axioms guard
#print axioms uniqueLabel
#print axioms powerTransfer
end HeadCut
