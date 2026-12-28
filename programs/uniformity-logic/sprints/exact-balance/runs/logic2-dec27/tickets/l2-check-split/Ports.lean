import Std

/- A trace records both local port numbers at each step. Neither the
   degree bound nor the existence of a suitable projection is assumed
   here. Theorems below concern the reconstruction, given matching data. -/
namespace PortCheck
variable {V A : Type}

structure Net (V : Type) where
  edge : V → Nat → V → Nat → Prop
  flip : ∀ {x i y j}, edge x i y j → edge y j x i
  det : ∀ {x i y j z k}, edge x i y j → edge x i z k → y = z ∧ j = k

abbrev Trace := List (Nat × Nat)

inductive Walk (G : Net V) : V → Trace → V → Prop where
  | nil (x) : Walk G x [] x
  | cons {x i y j w z} : G.edge x i y j → Walk G y w z → Walk G x ((i,j)::w) z

variable {G H F : Net V} {x y z : V} {u w : Trace}

theorem splitWalk (h : Walk G x (u ++ w) z) :
    ∃ y, Walk G x u y ∧ Walk G y w z := by
  induction u generalizing x with
  | nil => exact ⟨x, .nil _, h⟩
  | cons p u ih =>
    cases h with
    | cons e rest =>
      obtain ⟨mid, a, b⟩ := ih rest
      exact ⟨mid, .cons e a, b⟩

theorem uniqueEnd (h : Walk G x w y) (k : Walk G x w z) : y = z := by
  induction h with
  | nil => cases k; rfl
  | cons e rest ih =>
    cases k with
    | cons e' rest' =>
      obtain ⟨rfl, _⟩ := G.det e e'
      exact ih rest'

/-- Empty words, concatenation and enclosing a cancelled word by a
    matching port pair. Every free reduction to empty has this form. -/
inductive Cancels : Trace → Prop where
  | nil : Cancels []
  | join {u w} : Cancels u → Cancels w → Cancels (u ++ w)
  | wrap {u} (i j : Nat) : Cancels u → Cancels ((i,j)::(u ++ [(j,i)]))

theorem closed (c : Cancels w) (h : Walk G x w y) : x = y := by
  induction c generalizing x y with
  | nil => cases h; rfl
  | join _ _ l r =>
    obtain ⟨_, a, b⟩ := splitWalk h
    exact (l a).trans (r b)
  | wrap i j _ ih =>
    cases h with
    | cons e t =>
      obtain ⟨_, a, b⟩ := splitWalk t
      have same := ih a
      rw [← same] at b
      exact uniqueEnd (.cons (G.flip e) (.nil _)) b

def Sees (G H : Net V) (lab : V → A) : Nat → V → V → Prop
  | 0, x, y => lab x = lab y
  | n+1, x, y => lab x = lab y ∧ ∀ i v j, G.edge x i v j →
      ∃ v', H.edge y i v' j ∧ Sees G H lab n v v'

variable {lab : V → A} {m n L : Nat}

theorem labelEq (h : Sees G H lab n x y) : lab x = lab y := by
  cases n with
  | zero => exact h
  | succ => exact h.1

theorem restrict (h : Sees G H lab n x y) (le : m ≤ n) : Sees G H lab m x y := by
  induction m generalizing n x y with
  | zero => exact labelEq h
  | succ m ih =>
    cases n with
    | zero => omega
    | succ n =>
      refine ⟨h.1, ?_⟩
      intro i v j e
      obtain ⟨v', f, next⟩ := h.2 i v j e
      exact ⟨v', f, ih next (by omega)⟩

theorem chain (a : Sees G H lab n x y) (b : Sees H F lab n y z) :
    Sees G F lab n x z := by
  induction n generalizing x y z with
  | zero => exact (labelEq a).trans (labelEq b)
  | succ n ih =>
    refine ⟨a.1.trans b.1, ?_⟩
    intro i v j e
    obtain ⟨v', f, h⟩ := a.2 i v j e
    obtain ⟨v'', g, k⟩ := b.2 i v' j f
    exact ⟨v'', g, ih h k⟩

/-- A port's partner may change, provided the old views and the reverse
    port of the two partners agree. -/
def Pairing (G H : Net V) (lab : V → A) (L : Nat) : Prop :=
  ∀ x i v j, G.edge x i v j → ∃ v', H.edge x i v' j ∧ Sees G G lab L v v'

theorem preserves (pairs : Pairing G H lab L) (le : n ≤ L) (x : V) :
    Sees G H lab n x x := by
  induction n generalizing x with
  | zero => exact Eq.refl _
  | succ n ih =>
    refine ⟨rfl, ?_⟩
    intro i v j e
    obtain ⟨v', f, view⟩ := pairs x i v j e
    exact ⟨v', f, chain (restrict view (by omega : n ≤ L)) (ih (by omega) v')⟩

theorem follow (view : Sees G H lab n x y) (p : Walk G x w z) (le : w.length ≤ n) :
    ∃ t, Walk H y w t ∧ lab z = lab t := by
  induction p generalizing n y with
  | nil => exact ⟨y, .nil _, labelEq view⟩
  | cons e _ ih =>
    simp only [List.length_cons] at le
    cases n with
    | zero => omega
    | succ n =>
      obtain ⟨v', f, rest⟩ := view.2 _ _ _ e
      obtain ⟨t, tail, same⟩ := ih rest (by omega)
      exact ⟨t, .cons f tail, same⟩

theorem keepReturn (pairs : Pairing G H lab L) (p : Walk G x w x)
    (le : w.length ≤ L) (c : Cancels w) : Walk H x w x := by
  obtain ⟨t, h, _⟩ := follow (preserves pairs (Nat.le_refl _) x) p le
  have eq := closed c h
  exact eq.symm ▸ h

/-- The separating label is needed only for the old pair of endpoints
    in the comparison under consideration. -/
theorem reflectReturn (pairs : Pairing G H lab L) (p : Walk G x w z)
    (q : Walk H x w x) (le : w.length ≤ L) (separates : lab z = lab x → z = x) :
    z = x := by
  obtain ⟨_, h, same⟩ := follow (preserves pairs (Nat.le_refl _) x) p le
  exact separates (same.trans (congrArg lab (uniqueEnd h q)))

#print axioms splitWalk
#print axioms uniqueEnd
#print axioms closed
#print axioms restrict
#print axioms chain
#print axioms preserves
#print axioms follow
#print axioms keepReturn
#print axioms reflectReturn
end PortCheck
