import Std

/-!
A threshold on the mean of the positive cuts and the converse three rows.
The forward inequalities use common-denominator weights. Indices A, B, C
can describe different blocks. No relation between distinct draws is used.
-/
namespace Three

variable {A B C X : Type}

-- Before changing the fresh block the guard mass is L.
def Small (h : X → Bool) (u : X → Nat) (L M : Nat) : Prop :=
  ∀ x, h x = false → 3 * u x ≤ 3 * L + M

theorem slice (a : A) (b : B) (c : C)
    (f : A → Bool) (g : B → Bool) (h : C → Bool)
    (u : A → B → C → Nat) (M : Nat) (cap : ∀ x y z, u x y z ≤ M) :
    Small f (fun x => u x b c) (u a b c) M ∨
    (∃ x, f x = false ∧ Small g (fun y => u x y c) (u x b c) M) ∨
    (∃ x y, f x = false ∧ g y = false ∧ Small h (u x y) (u x y c) M) := by
  by_cases first : ∃ x, f x = false ∧ 3 * u x b c > 3 * u a b c + M
  · obtain ⟨x, hx, rx⟩ := first
    by_cases second : ∃ y, g y = false ∧ 3 * u x y c > 3 * u x b c + M
    · obtain ⟨y, hy, ry⟩ := second
      right
      right
      refine ⟨x, y, hx, hy, ?_⟩
      intro z _
      have bound := cap x y z
      omega
    · right
      left
      refine ⟨x, hx, ?_⟩
      intro y hy
      exact Nat.le_of_not_gt (fun hr => second ⟨y, hy, hr⟩)
  · left
    intro x hx
    exact Nat.le_of_not_gt (fun hr => first ⟨x, hx, hr⟩)

-- r/(3M) for the one-NOT law gives r/(12M) for the positive law.
-- The two cuts receive mass 3M each. The remaining mass 6M is split
-- between one (offset below) and zero.
def offset (M L : Nat) := 4 * M - 3 * L

theorem positive (f : X → Bool) (u v : X → Nat) (L M r : Nat)
    (cap : L ≤ M) (low : ∀ x, L ≤ u x) (sm : Small f u L M)
    (win : ∀ x, f x = true → 2 * M + r ≤ 3 * v x)
    (lose : ∀ x, f x = false → 3 * v x + r ≤ M) :
    offset M L + (2 * M + 3 * L) = 6 * M ∧
    ∀ x, let s := offset M L + 3 * (u x + v x)
         (f x = true → 6 * M + r ≤ s) ∧ (f x = false → s + r ≤ 6 * M) := by
  unfold offset
  refine ⟨by omega, ?_⟩
  intro x
  constructor
  · intro h
    have h₁ := low x
    have h₂ := win x h
    omega
  · intro h
    have h₁ := sm x h
    have h₂ := lose x h
    omega

-- g is a guard, y the true answer of the one-NOT block.
-- The two positive cuts are evaluated here by their semantic values.
def firstCut (g y : Bool) : Bool := g || y
def secondCut (g y : Bool) : Bool := g && y

theorem cuts (g z₀ z₁ : Bool) :
    let y := if g then z₀ else z₁
    firstCut g y = (g || z₁) ∧ secondCut g y = (g && z₀) ∧
    (firstCut g y).toNat + (secondCut g y).toNat = g.toNat + y.toNat := by
  cases g <;> cases z₀ <;> cases z₁ <;> decide

-- The first block has weight 2p, the other two have weight one.
def wt (p a b c : Bool) : Nat := 2 * (p && a).toNat + b.toNat + c.toNat

def rank (p a b c : Bool) : Nat :=
  if a && b && c then 3 else wt p a b c

def row (j U V : Nat) (Q : Bool) : Bool :=
  Q || decide (j + 3 ≤ V) || (decide (j ≤ V) && !(decide (j ≤ U)))

def votes (p a b c x y z : Bool) : Nat :=
  let u := rank p a b c
  let v := 1 + wt p (firstCut a x) (firstCut b y) (firstCut c z)
  let q := secondCut a x || secondCut b y || secondCut c z
  (row 1 u v q).toNat + (row 2 u v q).toNat + (row 3 u v q).toNat

-- Universal over all input patterns, including multiple winners.
set_option maxRecDepth 2000 in
set_option maxHeartbeats 2500000 in
theorem voteBounds : ∀ p a b c x y z : Bool,
    let n := votes p a b c x y z
    (x = true → 1 + 2 * p.toNat ≤ n) ∧
    ((y || z) = true → 2 ≤ n) ∧
    ((x || y || z) = false → n = (if a && b && c then 2 * p.toNat else 1)) := by
  decide

-- Additional mass 8d/(9M+8d) on the last two blocks, where d/M
-- is the positive excess. Units here are 1 / (12 (9M+8d)).
theorem mixture (M d : Nat) (h : 2 * d ≤ M) :
    12 * 9 * (2 * M + 2 * d) ≥ 3 * (8 * (9 * M + 8 * d) + 8 * d) ∧
    8 * 9 * M + 9 * 8 * d = 8 * (9 * M + 8 * d) + 8 * d ∧
    12 * (9 * M + 8 * d) ≤ 156 * M := by
  omega

-- Same-bit width reduction, using v = guard mass and w = output mass.
-- In the last cell v = M is possible. Its endpoint must stay in cell two.
def cell (v M : Nat) := min 2 (3 * v / M)

theorem oddCut (M v w j : Nat) (f : Bool) (pos : 0 < M) (cap : v ≤ M)
    (idx : j ≤ 2) (yes : f = true → 2 * M < 3 * w)
    (no : f = false → 3 * w < M) :
    (2 * j + 1 ≤ 2 * cell v M + f.toNat) ↔
      (j < 2 ∧ (j + 1) * M ≤ 3 * v) ∨
      (j * M ≤ 3 * v ∧ (j + 2) * M < 3 * (v + w)) := by
  have t1 := Nat.le_div_iff_mul_le pos (x := 1) (y := 3 * v)
  have t2 := Nat.le_div_iff_mul_le pos (x := 2) (y := 3 * v)
  unfold cell
  have casesJ : j = 0 ∨ j = 1 ∨ j = 2 := by omega
  rcases casesJ with rfl | rfl | rfl <;> cases f <;>
    simp at * <;> omega

#print axioms slice
#print axioms positive
#print axioms cuts
#print axioms voteBounds
#print axioms mixture
#print axioms oddCut

end Three
