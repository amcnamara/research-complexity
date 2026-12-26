import Std.Tactic

/-! Positive separation at a single negated guard. This file uses the order
of the frozen replies. Circuit construction and costs are separate. -/
namespace Sites
open Classical
variable {I J : Type}
abbrev W (I : Type) := I → Prop
abbrev Test (I : Type) := W I → Prop
def sub (x y : W I) := ∀ i, x i → y i
def mono (f : Test I) := ∀ ⦃x y⦄, sub x y → f x → f y
def del (x : W I) (i : I) : W I := fun k => x k ∧ k ≠ i
def need (b : Test I) (y : W I) : W I := fun i => ¬ b (del y i)
def piv (g : Test I) (y : W I) : W I := fun i => y i ∧ ¬ g (del y i)
theorem self (x : W I) : sub x x := fun _ h => h

-- Lower branch b is used when g is low. Upper branch a is used when g is high.
structure Source (I : Type) where
  a : Test I
  b : Test I
  g : Test I
  f : Test I
  mf : mono f
  mg : mono g
  ma : mono a
  mb : mono b
  bounds : ∀ x, (a x → f x) ∧ (f x → b x)
  high : ∀ x, g x → f x → a x
  low : ∀ x, ¬ g x → b x → f x

variable (s : Source I) (u : J → W I → W I)
def order : Prop := ∀ j ⦃x y⦄, sub x y → sub (u j x) (u j y)
def extensive : Prop := ∀ j x, sub x (u j x)
def cover (x : W I) : Prop :=
  ∃ j, u j x = x ∧ s.g (u j (piv s.g x))

-- Formula (2), before using dual gates for the negative expression.
def repaired (x : W I) :=
  s.b x ∧ ∀ j, s.a (u j x) ∨ ¬ s.g (u j (need s.b x))

theorem fix (m : order u) (e : extensive u) (x : W I)
    (good : s.g x → ¬ s.f x → cover s u x) : repaired s u x ↔ s.f x := by
  constructor
  · rintro ⟨bx,clauses⟩
    by_cases h : s.g x
    · apply Classical.byContradiction
      intro nf
      obtain ⟨j,eq,on⟩ := good h nf
      have le : sub (piv s.g x) (need s.b x) := by
        intro i pi yes
        apply nf
        exact s.mf (fun _ h => h.1) (s.low _ pi.2 yes)
      rcases clauses j with a|bad
      · rw [eq] at a
        exact nf ((s.bounds x).1 a)
      · exact bad (s.mg (m j le) on)
    · exact s.low x h bx
  · intro fx
    have bx := (s.bounds x).2 fx
    refine ⟨bx,fun j => ?_⟩
    have le : sub (need s.b x) x := by
      intro i off
      apply Classical.byContradiction
      intro hi
      apply off
      exact s.mb (fun k h => ⟨h,fun eq => hi (eq ▸ h)⟩) bx
    exact (Classical.em (s.g (u j (need s.b x)))).elim
      (fun on => Or.inl (s.high _ (s.mg (m j le) on) (s.mf (e j x) fx))) Or.inr

-- The exact directed interval test (5).
def hits (g : Test I) (x y : W I) (j : J) :=
  sub x (u j x) ∧ sub (u j x) (u j y) ∧ sub (u j y) y ∧ (g (u j x) ↔ g (u j y))

-- The two experiments for necessity, with arbitrary ordered query words l,r.
def a₁ (g : Test I) (x l : W I) := g l ∧ sub x l
def a₂ (g : Test I) (y r : W I) := g r ∧ ¬ sub r y
def b₁ (g : Test I) (x l : W I) := g l ∨ sub x l
def b₂ (g : Test I) (y r : W I) := g r ∨ ¬ sub r y

theorem first_drop {g : Test I} (m : mono g) (x y l r : W I) (lr : sub l r)
    (drop : (a₁ g x l ∧ ¬ a₂ g y r) ∨ (b₁ g x l ∧ ¬ b₂ g y r)) :
    sub x l ∧ sub r y ∧ (g l ↔ g r) := by
  rcases drop with ⟨⟨gl,xl⟩,no⟩|⟨one,no⟩
  · exact ⟨xl,Classical.byContradiction fun n => no ⟨m lr gl,n⟩,
      ⟨m lr,fun _ => gl⟩⟩
  · have nr : ¬ g r := fun yes => no (Or.inl yes)
    have nl := mt (m lr) nr
    exact ⟨one.resolve_left nl,Classical.byContradiction fun n => no (Or.inr n),
      ⟨m lr,fun h => (nr h).elim⟩⟩

def accepts (domain : Test I) (x : W I) :=
  s.a x ∨ (s.b x ∧ ∃ z, domain z ∧ sub z x ∧ ¬ s.g z ∧
    ∀ j, sub z (u j z) →
      (s.g (u j z) → s.a (u j x)) ∧ (¬ s.g (u j z) → s.b (u j x)))

theorem interval (domain : Test I)
    (all : ∀ z y, domain z → domain y → sub z y → ¬ s.g z → s.g y →
      ∃ j, hits u s.g z y j)
    (x : W I) (inBand : domain x) : accepts s u domain x ↔ s.f x := by
  constructor
  · rintro (a|⟨b,z,dz,zx,gz,replies⟩)
    · exact (s.bounds x).1 a
    by_cases on : s.g x
    · obtain ⟨j,l,_,r,e⟩ := all z x dz inBand zx gz on
      have tests := replies j l
      apply s.mf r
      by_cases h : s.g (u j z)
      · exact (s.bounds _).1 (tests.1 h)
      · exact s.low _ (mt e.mpr h) (tests.2 h)
    · exact s.low x on b
  · intro yes
    by_cases on : s.g x
    · exact .inl (s.high x on yes)
    refine .inr ⟨(s.bounds x).2 yes,x,inBand,self x,on,fun j le => ?_⟩
    exact ⟨fun high => s.high _ high (s.mf le yes),fun _ => (s.bounds _).2 (s.mf le yes)⟩

#print axioms fix
#print axioms first_drop
#print axioms interval
end Sites
