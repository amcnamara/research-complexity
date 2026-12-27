import Cross

open TotalCode
namespace GrowingAxes

variable {I X : Type}

def fresh (r z : Word I) : Word I := fun i => z i ∧ ¬r i
def join (r z : Word I) : Word I := fun i => r i ∨ z i

theorem countJoin (l : List I) (r z : Word I) :
    size l (join r z) = size l r + size l (fresh r z) := by
  classical
  induction l with
  | nil => simp [size]
  | cons i l ih =>
    simp only [size,List.filter_cons,join,fresh] at ih ⊢
    by_cases h : r i <;> by_cases p : z i <;> simp [h,p] at ih ⊢ <;> omega

theorem belowJoin {r x y : Word I} (h : sub (fresh r x) (fresh r y)) :
    sub (join r x) (join r y) := by
  intro i p
  rcases p with q | q
  · exact Or.inl q
  by_cases e : r i
  · exact Or.inl e
  exact Or.inr (h i ⟨q,e⟩).1

theorem shortUp (l : List I) (u : Gate I) (a : Nat)
    {x y : Word I} (xy : sub x y) (hit : short l u a x) :
    short l u a y := by
  obtain ⟨s,h,b,k⟩ := hit
  exact ⟨s,fun i p => xy i (h i p),b,k⟩

variable (l : List I) (u v : Gate I) (a b : Nat)

/-- The axis is below the join, and the join below the actual mixed image.
    The two endpoint signs coincide. -/
theorem interval {r x y : Word I} (p : Prop)
    (rx : sub r y) (xx : sub x y)
    (left : p → short l u a x) (right : ¬p → short l v b (bar y)) :
    (p → short l u a (join r x)) ∧
    (¬p → short l v b (bar (join r x))) := by
  constructor
  · exact fun h => shortUp l u a (fun _ t => Or.inr t) (left h)
  · intro bad
    refine shortUp l v b ?_ (right bad)
    intro i h s
    exact h (s.elim (rx i) (xx i))

/-- Recovery at the first end uses exactness only on false words. -/
theorem firstEnd (cross : intersecting l u a v b) (hu : mon u)
    (z : Word I) (p : Prop) (h : Nat)
    (left : p → short l u a z) (right : ¬p → short l v b (bar z))
    (bound : ¬p → size l z ≤ a+h) :
    prune l u a h z ↔ p := by
  constructor
  · intro hit
    apply Classical.byContradiction
    intro np
    exact conflict l u a v b cross (fun _ y => y)
      (recovers l u a h z (bound np) hit) (right np)
  exact fun t => persists l u a hu h z (left t)

/-- A true point adds at least one label to the last false anchor.
    This saves the final unit in the sum of costs. -/
theorem lastEnd (cross : intersecting l u a v b) (hv : mon v)
    (r z : Word I) (p : Prop) (h : Nat)
    (full : ∀ i, i ∈ l) (anchor : short l v b (bar r))
    (left : p → short l u a (join r z))
    (right : ¬p → short l v b (bar (join r z)))
    (bound : l.length ≤ size l r + b + h + 1) :
    (¬prune l v b h (bar (join r z))) ↔ p := by
  classical
  constructor
  · intro n
    exact Classical.byContradiction fun np => n
      (persists l v b hv h _ (right np))
  intro t hit
  have big : 0 < size l (fresh r z) := by
    apply Classical.byContradiction
    intro small
    refine conflict l u a v b cross ?_ (left t) anchor
    intro i s
    rcases s with known | add
    · exact known
    exact Classical.byContradiction fun miss =>
      small (Nat.zero_lt_of_lt (strict l (fresh r z) i (full i) ⟨add,miss⟩))
  have cnt := countJoin l r z
  have comp := complement l (join r z)
  exact conflict l u a v b cross (fun _ x => x) (left t)
    (recovers l v b h _ (by omega) hit)

/-- The enumeration is the existential over a set of distinct patterns.
    Repeated input points with one pattern take the same term. -/
theorem enumerate (cross : intersecting l u a v b)
    (f : X → Prop) (r : Word I) (z : X → Word I) (h : Nat)
    (left : ∀ x, f x → short l u a (join r (z x)))
    (right : ∀ x, ¬f x → short l v b (bar (join r (z x))))
    (cap : ∀ x, ¬f x → size l (fresh r (z x)) ≤ h) (x : X) :
    f x ↔ (h < size l (fresh r (z x)) ∨
      ∃ y, f y ∧ size l (fresh r (z y)) ≤ h ∧ sub (fresh r (z y)) (fresh r (z x))) := by
  constructor
  · intro t
    rcases Nat.lt_or_ge h (size l (fresh r (z x))) with high | low
    · exact Or.inl high
    exact Or.inr ⟨x,t,low,fun _ e => e⟩
  intro cert
  apply Classical.byContradiction
  intro n
  rcases cert with high | ⟨y,t,_,inc⟩
  · exact Nat.not_lt_of_ge (cap x n) high
  exact conflict l u a v b cross (belowJoin inc) (left y t) (right x n)

theorem affordable (prices : List Nat) (d h : Nat)
    (total : prices.sum = d) (cap : d < (h+1)*prices.length) :
    ∃ x ∈ prices, x ≤ h := by
  induction prices generalizing d with
  | nil => simp at cap
  | cons x xs ih =>
    by_cases yes : x ≤ h
    · exact ⟨x,by simp,yes⟩
    simp only [List.sum_cons] at total
    simp only [List.length_cons,Nat.mul_succ] at cap
    obtain ⟨y,m,p⟩ := ih xs.sum rfl (by omega)
    exact ⟨y,List.mem_cons_of_mem _ m,p⟩

theorem floorBudget (prices : List Nat) (nonempty : 0 < prices.length) :
    ∃ x ∈ prices, x ≤ prices.sum / prices.length := by
  apply affordable prices prices.sum _ rfl
  exact (Nat.div_lt_iff_lt_mul nonempty).mp (Nat.lt_succ_self _)

#print axioms countJoin
#print axioms interval
#print axioms firstEnd
#print axioms lastEnd
#print axioms enumerate
#print axioms floorBudget

end GrowingAxes
