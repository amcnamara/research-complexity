/- Finite consequences of the clock and local Boolean equations on
one candidate edge. No assumptions on disconnected components. -/
namespace SwitchGuards

theorem clock : ∀ a b c d e : Bool,
    ((e = false ∧ b = (b && a) ∧ c = (c && b) ∧ d = (d && c)) ↔
     (a,b,c,d,e) = (false,false,false,false,false) ∨
     (a,b,c,d,e) = (true,false,false,false,false) ∨
     (a,b,c,d,e) = (true,true,false,false,false) ∨
     (a,b,c,d,e) = (true,true,true,false,false) ∨
     (a,b,c,d,e) = (true,true,true,true,false)) := by
  intro a b c d e
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> decide

/-- Two guards, one for each literal, enforce matching a payload
once the associated time has arrived. -/
theorem early : ∀ t x y u v : Bool,
    ((x = (t && x) ∧ u = (t && !u && x && !y) ∧
      v = (t && !v && !x && y)) ↔
     (x = (t && y) ∧ u = false ∧ v = false)) := by decide

/-- A last step survives exactly when both the proposed head and
the corresponding required tail have value one. -/
theorem late : ∀ t x y h v : Bool,
    ((h = (t && !h && !y) ∧ v = (t && !v && !x)) ↔
     (h = false ∧ v = false ∧ (t = true → (x = true ∧ y = true)))) := by decide

#print axioms clock
#print axioms early
#print axioms late
end SwitchGuards
