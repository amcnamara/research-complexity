import Std

/- One active seam pair is fixed. A local run records the input to the
   returning lane, its bit, the two output labels and both multipliers.
   All hypotheses, including the rule at the active pair, are explicit. -/
namespace Contour

structure ProductLaws (A : Type) where
  e : A
  op : A → A → A
  assoc : ∀ a b c, op (op a b) c = op a (op b c)
  left : ∀ a, op e a = a
  right : ∀ a, op a e = a

variable {A : Type} (t : ProductLaws A)
local infixl:70 " ⋆ " => t.op

def power (a : A) : Nat → A
  | 0 => t.e
  | k+1 => power a k ⋆ a

abbrev Step (A : Type) := A → A → A → Bool → A → A → A → A → Prop

variable (step : Step A)

def walk : List Bool → List A → A → A → A → A → A → A → Prop
  | [], [], x, y, u, v, p, q => u = x ∧ v = y ∧ p = t.e ∧ q = t.e
  | b :: bs, z :: zs, x, y, u, v, p, q =>
    ∃ x' y' r s p' q', step x y z b x' y' r s ∧
      walk bs zs x' y' u v p' q' ∧ p = r ⋆ p' ∧ q = s ⋆ q'
  | _, _, _, _, _, _, _, _ => False

theorem commute_power (a : A) (k : Nat) :
    a ⋆ power t a k = power t a k ⋆ a := by
  induction k with
  | zero => simp only [power, t.left, t.right]
  | succ _ ih => rw [power, ← t.assoc, ih]

def pick (y z : A) (b : Bool) : A := if b then z else y

-- Only the rule at X,Y is needed. Intermediate pairs are unrestricted.
theorem classify (X Y Z : A)
    (rule : ∀ a b u v r s, step X Y a b u v r s ↔
      a = pick Y Z b ∧ u = X ∧ v = Y ∧ r = t.e ∧ s = Y)
    (bs : List Bool) (zs : List A) (u v p q : A) :
    walk t step bs zs X Y u v p q ↔
      zs = bs.map (pick Y Z) ∧ u = X ∧ v = Y ∧ p = t.e ∧ q = power t Y bs.length := by
  induction bs generalizing zs u v p q with
  | nil => cases zs <;> simp [walk, power]
  | cons b bs ih =>
    cases zs with
    | nil => simp [walk]
    | cons a zs =>
      constructor
      · rintro ⟨x, y, r, s, p', q', h, w, rfl, rfl⟩
        obtain ⟨rfl, rfl, rfl, rfl, rfl⟩ := (rule _ _ _ _ _ _).mp h
        obtain ⟨rfl, rfl, rfl, rfl, rfl⟩ := (ih _ _ _ _ _).mp w
        exact ⟨rfl, rfl, rfl, t.left _, commute_power t _ _⟩
      · simp only [List.map_cons, List.cons.injEq]
        rintro ⟨⟨rfl, rfl⟩, rfl, rfl, rfl, rfl⟩
        exact ⟨u, v, t.e, v, t.e, power t v bs.length,
          (rule _ _ _ _ _ _).mpr ⟨rfl, rfl, rfl, rfl, rfl⟩,
          (ih _ _ _ _ _).mpr ⟨rfl, rfl, rfl, rfl, rfl⟩,
          (t.left _).symm, (commute_power t _ _).symm⟩

theorem decode [DecidableEq A] (Y Z : A) (different : Z ≠ Y) (bs : List Bool) :
    (bs.map (pick Y Z)).map (fun a => decide (a ≠ Y)) = bs := by
  induction bs with
  | nil => rfl
  | cons b bs ih => cases b <;> simp only [List.map_cons, ih] <;> simp [pick, different]

-- J is the inverse meridian. The second transport law is obtained by
-- continuing from the Y port to the M port on the closed seed.
theorem framed (Y M B C J : A) (back : Y ⋆ C = C ⋆ M)
    (undo : M ⋆ J = t.e) (w n : Nat) :
    B ⋆ power t Y n ⋆ C ⋆ power t J (w+n) = B ⋆ C ⋆ power t J w := by
  induction n with
  | zero => simp only [power, t.right, Nat.add_zero]
  | succ n ih =>
    change B ⋆ (power t Y n ⋆ Y) ⋆ C ⋆ (power t J (w+n) ⋆ J) = _
    rw [← commute_power t J, ← t.assoc B, t.assoc _ Y C, back,
        ← t.assoc _ C M, t.assoc _ M, ← t.assoc M J, undo, t.left, ih]

#print axioms classify
#print axioms decode
#print axioms framed

end Contour
