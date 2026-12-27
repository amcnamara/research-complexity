import Std

/-!
An unsplit middle group and one full exterior lie on the same side of a
prefix cut. The other exterior's projected bits may each live on either
side. Covers need no independence assumption on those bits.
-/
namespace CutReview

abbrev Row (p : Nat) := Fin p → Bool
variable {p : Nat}

def Clean (x y : Row p) : Prop := ∀ i, x i = y i

def Before (x y : Row p) (j : Fin p) : Prop := ∀ i, i < j → x i = y i

/-- Both exterior words have their first disagreement with the middle at j. -/
def Fails (x y z : Row p) : Prop :=
  ∃ j, Before x y j ∧ Before z y j ∧ x j ≠ y j ∧ z j ≠ y j

theorem exchange (x y z : Row p) : Fails x y z ↔ Fails z y x := by
  constructor <;> rintro ⟨j, a, b, c, d⟩ <;> exact ⟨j, b, a, d, c⟩

private theorem firstOrClean (x y : Row p) :
    Clean x y ∨ ∃ j, Before x y j ∧ x j ≠ y j := by
  have aux (m : Nat) : (∀ i : Fin p, i.val < m → x i = y i) ∨
      ∃ j, Before x y j ∧ x j ≠ y j := by
    induction m with
    | zero => exact .inl (by intros; omega)
    | succ m ih =>
      rcases ih with h | h
      · by_cases bad : ∃ i : Fin p, i.val < m+1 ∧ x i ≠ y i
        · obtain ⟨j, hj, diff⟩ := bad
          exact .inr ⟨j, fun i hi => h i (by omega), diff⟩
        · exact .inl (fun i hi => Classical.byContradiction fun ne => bad ⟨i, hi, ne⟩)
      · exact .inr h
  exact (aux p).imp_left (fun h i => h i i.isLt)

/-- The label can omit the location of the first local mismatch. -/
theorem certificate (x y z : Row p) :
    ¬ Fails x y z ↔ Clean x y ∨ ∃ i, Before x y i ∧ x i ≠ z i := by
  constructor
  · intro pass
    rcases firstOrClean x y with h | ⟨j, earlier, diff⟩
    · exact .inl h
    right
    apply Classical.byContradiction
    intro none
    have same (i : Fin p) (hi : i ≤ j) : x i = z i :=
      Classical.byContradiction fun ne =>
        none ⟨i, fun k hk => earlier k (by omega), ne⟩
    apply pass
    refine ⟨j, earlier, ?_, diff, ?_⟩
    · intro i hi
      exact (same i (by omega)).symm.trans (earlier i hi)
    · exact fun he => diff ((same j (by omega)).trans he)
  · rintro (clean | ⟨i, before, diff⟩) ⟨j, left, right, a, b⟩
    · exact a (clean j)
    · by_cases lt : i < j
      · exact diff ((left i lt).trans (right i lt).symm)
      by_cases gt : j < i
      · exact a (before j gt)
      have : i = j := by omega
      subst i
      revert a b diff
      cases x j <;> cases y j <;> cases z j <;> simp

theorem diagonal (x y : Row p) : ¬ Fails x y x ↔ Clean x y := by
  simp [certificate]

variable {A B : Type}

/-- Each requested bit is some function of only one side. -/
abbrev Bit (A B : Type) := (A → Bool) ⊕ (B → Bool)

def read (r : Bit A B) (a : A) (b : B) : Bool :=
  match r with
  | .inl f => f a
  | .inr f => f b

def onA (r : Bit A B) (a : A) (v : Bool) : Prop :=
  match r with
  | .inl f => v ≠ f a
  | .inr _ => True

def onB (r : Bit A B) (b : B) (v : Bool) : Prop :=
  match r with
  | .inl _ => True
  | .inr f => v ≠ f b

theorem apart (r : Bit A B) (a : A) (b : B) (v : Bool) :
    v ≠ read r a b ↔ onA r a v ∧ onB r b v := by
  cases r <;> simp [read, onA, onB]

abbrev Label (p : Nat) := Option (Fin p × Bool)

variable (x y : A → Row p) (z : Fin p → Bit A B)

def here (a : A) : Label p → Prop
  | none => Clean (x a) (y a)
  | some (i, v) => Before (x a) (y a) i ∧ x a i = v ∧ onA (z i) a v

def there (b : B) : Label p → Prop
  | none => True
  | some (i, v) => onB (z i) b v

theorem rectangles (a : A) (b : B) :
    ¬ Fails (x a) (y a) (fun i => read (z i) a b) ↔
      ∃ l, here x y z a l ∧ there z b l := by
  rw [certificate]
  constructor
  · rintro (clean | ⟨i, before, diff⟩)
    · exact ⟨none, clean, trivial⟩
    · obtain ⟨u, v⟩ := (apart (z i) a b (x a i)).mp diff
      exact ⟨some (i, x a i), ⟨before, rfl, u⟩, v⟩
  · rintro ⟨_ | ⟨i, v⟩, h, k⟩
    · exact .inl h
    · simp only [here, there] at h k
      obtain ⟨before, eq, u⟩ := h
      subst v
      exact .inr ⟨i, before, (apart (z i) a b (x a i)).mpr ⟨u, k⟩⟩

/-- A group cut through its middle can expose its entire local tuple.
This also applies to a failure witness. Inconsistent bit labels are harmless. -/
def eqA (r : Bit A B) (a : A) (v : Bool) : Prop :=
  match r with
  | .inl f => f a = v
  | .inr _ => True

def eqB (r : Bit A B) (b : B) (v : Bool) : Prop :=
  match r with
  | .inl _ => True
  | .inr f => f b = v

theorem expose {I : Type} (s : I → Bit A B) (test : (I → Bool) → Prop) (a : A) (b : B) :
    test (fun i => read (s i) a b) ↔
      ∃ w : I → Bool, (test w ∧ ∀ i, eqA (s i) a (w i)) ∧ ∀ i, eqB (s i) b (w i) := by
  constructor
  · intro h
    refine ⟨fun i => read (s i) a b, ⟨h, ?_⟩, ?_⟩ <;>
      intro i <;> cases hr : s i <;> simp [hr, eqA, eqB, read]
  · rintro ⟨w, ⟨ok, u⟩, v⟩
    have eq : (fun i => read (s i) a b) = w := by
      funext i
      specialize u i
      specialize v i
      cases h : s i <;> simp [h, eqA, eqB, read] at u v ⊢ <;> assumption
    exact eq.symm ▸ ok

/-- The tests for different groups can overlap on both sides. -/
theorem combine {I : Type} {D : I → Type}
    (L : (i : I) → A → D i → Prop) (R : (i : I) → B → D i → Prop) (a : A) (b : B) :
    (∀ i, ∃ w, L i a w ∧ R i b w) ↔
      ∃ labels : (i : I) → D i, (∀ i, L i a (labels i)) ∧ (∀ i, R i b (labels i)) := by
  constructor
  · intro h
    obtain ⟨w, ok⟩ := Classical.axiomOfChoice h
    exact ⟨w, fun i => (ok i).1, fun i => (ok i).2⟩
  · rintro ⟨labels, l, r⟩ i
    exact ⟨labels i, l i, r i⟩

end CutReview

#print axioms CutReview.exchange
#print axioms CutReview.certificate
#print axioms CutReview.diagonal
#print axioms CutReview.rectangles
#print axioms CutReview.expose
#print axioms CutReview.combine
