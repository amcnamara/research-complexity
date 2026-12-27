import Std

namespace IndependentBlocks

/- H is the definite yes gate, J the dense false filter.
   s is the number of outside bits. With H false, the gated word
   is sparse. A true input keeps the entire outside word. -/
theorem sparse (goal h j : Prop) (s t d : Nat)
    (narrow : t < d) (covered : goal → t < s → h)
    (keep : goal → s ≤ t → j) (reject : ¬goal → d ≤ s → ¬j)
    (low : ¬h) :
    (goal → j) ∧ (j → s < d) := by
  have small : goal → s ≤ t := fun g => Nat.le_of_not_lt fun big => low (covered g big)
  refine ⟨fun g => keep g (small g),?_⟩
  intro on
  by_cases g : goal
  · exact Nat.lt_of_le_of_lt (small g) narrow
  exact Nat.lt_of_not_ge fun large => reject g large on

variable {I : Type}
abbrev Word (I : Type) := I → Prop
def sub (x y : Word I) := ∀ i, x i → y i

theorem gated (x : Word I) (y z : Word I → Prop) (j goal : Prop)
    (up : ∀ a b, sub a b → y a → y b)
    (down : ∀ a b, sub a b → z b → z a)
    (yes : goal → y x) (no : ¬goal → z x) (keep : goal → j) :
    (goal → y (fun i => j ∧ x i)) ∧
    (¬goal → z (fun i => j ∧ x i)) := by
  exact ⟨fun g => up _ _ (fun _ p => ⟨keep g,p⟩) (yes g),
    fun g => down _ _ (fun _ p => p.2) (no g)⟩

/- Numeric identity and the two tight layer counts in (9). -/
theorem budget (m r l p q a b w dl dr d : Nat)
    (total : m = l+r+p+q) (gap : d+1 = w+dl+dr)
    (auxL : dl+w ≤ p) (auxR : dr+w ≤ q) (width : w ≤ l)
    (left : a = p-dl) (right : b = r+l-w+q-dr) :
    a+b+1+d = m := by omega

theorem tightLeft (core own rest i w p dl : Nat)
    (ok : i ≤ w) (aux : dl+w ≤ p)
    (layer : i ≤ core) (fill : p-dl-i ≤ own)
    (short : core+own+rest ≤ p-dl) :
    core = i ∧ own = p-dl-i ∧ rest = 0 := by omega

theorem tightRight (core own marks rest i w q dr r l : Nat)
    (ok : i ≤ w) (width : w ≤ l) (aux : dr+w ≤ q)
    (layer : l-i ≤ core) (fill : q-dr-(w-i) ≤ own)
    (all : r ≤ marks)
    (short : core+own+marks+rest ≤ r+l-w+q-dr) :
    core = l-i ∧ own = q-dr-(w-i) ∧ marks = r ∧ rest = 0 := by omega

theorem filler (g j z d w h : Nat) (pos : 1 ≤ j) (allowance : g ≤ d)
    (enough : g*(j-1)+d+w ≤ z) (layer : h ≤ w) :
    g*j ≤ z ∧ z-d-h-g*(j-1) ≤ z-g*j ∧
    g*(j-1)+(z-d-h-g*(j-1)) = z-d-h := by
  have eq : g*(j-1)+g = g*j := by
    rw [←Nat.mul_succ,show (j-1).succ = j by omega]
  omega

/- Abstract markers and exact layer witnesses on opposite supports.
   Disjointness in the core would send a positive block below a
   prescribed zero block. The two auxiliary sets need no comparison. -/
variable {B : Type}

theorem overlap (ys zs : Word I → Prop)
    (sound : ∀ x y, sub x y → ys x → zs y → False)
    (ls rs : B → Word I) (lm rm : B → Prop)
    (left : (∃ b, lm b) ∨ ∃ b, ys (ls b))
    (right : ∀ b, rm b ∧ zs (fun i => ¬ rs b i)) :
    (∃ b, lm b ∧ rm b) ∨ ∃ b i, ls b i ∧ rs b i := by
  rcases left with ⟨b,h⟩ | ⟨b,h⟩
  · exact Or.inl ⟨b,h,(right b).1⟩
  right
  apply Classical.byContradiction
  intro miss
  exact sound _ _ (fun i on hit => miss ⟨b,i,on,hit⟩) h (right b).2

theorem coverage (yes full pos neg : B → Prop)
    (marker : ∀ b, full b → yes b)
    (data : ∀ b, ¬full b → (yes b → pos b) ∧ (¬yes b → neg b)) :
    ((∃ b, yes b) → (∃ b, full b) ∨ ((∀ b, ¬full b) ∧ ∃ b, pos b)) ∧
    ((¬∃ b, yes b) → ∀ b, ¬full b ∧ neg b) := by
  constructor
  · rintro ⟨b,hb⟩
    by_cases live : ∃ b, full b
    · exact Or.inl live
    have empty : ∀ i, ¬full i := fun i h => live ⟨i,h⟩
    exact Or.inr ⟨empty,b,(data b (empty b)).1 hb⟩
  intro no b
  have nt : ¬yes b := fun on => no ⟨b,on⟩
  have off : ¬full b := fun on => nt (marker b on)
  exact ⟨off,(data b off).2 nt⟩

#print axioms sparse
#print axioms gated
#print axioms budget
#print axioms tightLeft
#print axioms tightRight
#print axioms filler
#print axioms overlap
#print axioms coverage
end IndependentBlocks
