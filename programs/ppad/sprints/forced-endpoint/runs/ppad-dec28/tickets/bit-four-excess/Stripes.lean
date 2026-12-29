import Std

/-! The three tests for changes in positive.md. -/
namespace FourStripes
set_option synthInstance.maxSize 4096
set_option maxRecDepth 4096

def bit (t : Bool) : Int := Int.ofNat t.toNat
def rule (a b c f : Bool) := (a || b) && (c || f)

def score (a b c f x y : Bool) : Int :=
  bit a * bit b + bit c * bit f +
  bit x * (bit b + bit f - 1) + bit y * (bit a + bit c - 1)

def weight (a b c f : Bool) := bit a + bit b + bit c + bit f

theorem linear : ∀ a b c f g : Bool,
    0 ≤ (bit (rule a b c f) - bit g) * (weight a b c f - 2) ∧
    ((bit (rule a b c f) - bit g) * (weight a b c f - 2) = 0 →
      rule a b c f ≠ g → weight a b c f = 2) := by decide

abbrev right (a b c f x y : Bool) :=
  (a,b,c,f,x,y) = (false,true,false,true,true,false)
abbrev left (a b c f x y : Bool) :=
  (a,b,c,f,x,y) = (true,false,true,false,false,true)

theorem horizontal : ∀ a b c f x y : Bool,
    weight a b c f = 2 →
    (rule a b c f = false → score a b c f x y = 1) ∧
    (rule a b c f = true → score a b c f x y ≤ 1 ∧
      (score a b c f x y = 1 → right a b c f x y ∨ left a b c f x y)) := by
  decide

theorem vertical : ∀ a b c f x y : Bool, weight a b c f = 2 →
    rule a b c f = false → score a c b f x y ≤ 1 ∧
    (score a c b f x y = 1 → right a c b f x y ∨ left a c b f x y) := by
  decide

theorem vertical_loss : ∀ a b c f x y : Bool,
    (right a b c f true false ∨ left a b c f false true) →
    score a c b f x y = 1 := by decide

#print axioms linear
#print axioms horizontal
#print axioms vertical
#print axioms vertical_loss
end FourStripes
