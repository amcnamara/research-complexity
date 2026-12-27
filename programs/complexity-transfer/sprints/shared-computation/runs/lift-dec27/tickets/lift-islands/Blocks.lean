import Std

/-! Directed paths in row positions. The last lemma uses centered coordinates. -/
namespace Blocks

def steps (h : Nat) (p : Nat → Int) :=
  ∀ i, i < h → p i ≤ p (i+1) ∧ p (i+1) ≤ p i+1

theorem crossing {h : Nat} (p q : Nat → Int) (hp : steps h p) (hq : steps h q)
    (first : p 0 ≤ q 0) (last : q h ≤ p h) : ∃ i ≤ h, p i = q i := by
  apply Classical.byContradiction
  intro fail
  have hne (i : Nat) (hi : i ≤ h) : p i ≠ q i := fun e => fail ⟨i, hi, e⟩
  have ordered (i : Nat) (hi : i ≤ h) : p i < q i := by
    induction i with
    | zero =>
        have := hne 0 hi
        omega
    | succ i ih =>
        have ha := ih (by omega)
        have hb := (hp i (by omega)).2
        have hc := (hq i (by omega)).1
        have hd := hne (i+1) hi
        omega
  have := ordered h (Nat.le_refl _)
  omega

theorem bracket {h : Nat} (left right back : Nat → Int)
    (hl : steps h left) (hr : steps h right) (hb : steps h back)
    (same : left 0 = right 0) (lo : left h ≤ back h) (hi : back h ≤ right h) :
    (∃ i ≤ h, back i = left i) ∨ (∃ i ≤ h, right i = back i) := by
  by_cases cmp : back 0 ≤ left 0
  · exact Or.inl (crossing back left hb hl cmp lo)
  exact Or.inr (crossing right back hr hb (by omega) hi)

def child (u v : Int) := u ≤ v ∧ v ≤ u+1

/-- Meeting implies the two cross connections by splicing. If all connections
    obey adjacency, both endpoints cannot differ simultaneously. -/
theorem compatible {a b x y : Int}
    (ax : child a x) (by' : child b y) (ay : child a y) (bx : child b x) :
    a = b ∨ x = y := by
  unfold child at *
  omega

/-- At a fork the suffixes leave through distinct children. -/
theorem fork {h i : Nat} (p q : Nat → Int) (hp : steps h p) (hq : steps h q)
    (hi : i < h) (atFork : p i = q i) (distinct : p (i+1) ≠ q (i+1)) :
    (p (i+1) = p i ∧ q (i+1) = p i + 1) ∨
    (p (i+1) = p i + 1 ∧ q (i+1) = p i) := by
  have := hp i hi
  have := hq i hi
  omega

/-- Ten times the coordinates of source and candidate target relative to
    the nominal source center. Windows have radius one tenth of the spacing. -/
theorem windows {a b lo hi f : Int} (pos : 0 < f) (h₁ : -f ≤ a) (h₂ : a ≤ f)
    (left : a-25*f ≤ lo ∧ lo ≤ a-15*f)
    (right : a+15*f ≤ hi ∧ hi ≤ a+25*f) :
    ((-11*f ≤ b ∧ b ≤ 11*f) → lo ≤ b ∧ b ≤ hi) ∧
    ((b ≤ -29*f ∨ 29*f ≤ b) → b < lo ∨ hi < b) := by
  omega

#print axioms crossing
#print axioms bracket
#print axioms compatible
#print axioms fork
#print axioms windows
end Blocks
