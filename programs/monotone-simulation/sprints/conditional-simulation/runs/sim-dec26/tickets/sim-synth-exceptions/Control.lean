import Std

namespace OneSided

variable {C : Type}

/-- The relation can contain loops. Covers can contain repeated colors. -/
def Covers (E : C → C → Prop) (s : List C) : Prop :=
  ∀ x y, E x y → x ∈ s ∨ y ∈ s

def Opt (E : C → C → Prop) (t : Nat) : Prop :=
  (∃ s, Covers E s ∧ s.length = t) ∧ (∀ s, Covers E s → t ≤ s.length)

def drop (E : C → C → Prop) (x : C) : C → C → Prop :=
  fun i j => E i j ∧ i ≠ x ∧ j ≠ x

variable {E : C → C → Prop} {x y : C} {a b t : Nat}

theorem oneDrop (all : Opt E t) (rest : Opt (drop E x) a) :
    a ≤ t ∧ t ≤ a + 1 := by
  obtain ⟨s, hs, e⟩ := all.1
  obtain ⟨u, hu, f⟩ := rest.1
  constructor
  · rw [← e]
    exact rest.2 s (fun i j h => hs i j h.1)
  · have h : Covers E (x :: u) := by
      intro i j ij
      by_cases ie : i = x
      · exact .inl (by simp [ie])
      by_cases je : j = x
      · exact .inr (by simp [je])
      rcases hu i j ⟨ij, ie, je⟩ with hi | hj
      · exact .inl (List.mem_cons_of_mem x hi)
      · exact .inr (List.mem_cons_of_mem x hj)
    simpa [f] using all.2 _ h

private theorem paid [DecidableEq C] {s : List C} (hs : Covers E s)
    (mem : x ∈ s) (rest : Opt (drop E x) a) : a + 1 ≤ s.length := by
  have e : Covers (drop E x) (s.erase x) := by
    rintro i j ⟨ij, hi, hj⟩
    rw [List.mem_erase_of_ne hi, List.mem_erase_of_ne hj]
    exact hs i j ij
  have p := rest.2 _ e
  rw [List.length_erase_of_mem mem] at p
  have hpos := List.length_pos_of_mem mem
  omega

theorem activeEdge [DecidableEq C] (all : Opt E t) (edge : E x y)
    (left : Opt (drop E x) a) (right : Opt (drop E y) b) :
    t = min (a+1) (b+1) := by
  obtain ⟨s, hs, e⟩ := all.1
  have hx := oneDrop all left
  have hy := oneDrop all right
  rcases hs x y edge with i | j
  · have := paid hs i left
    omega
  · have := paid hs j right
    omega

/- A term for one endpoint. The color has u active vertices, and all
   other colors together have r. Removing the endpoint from the count
   costs exactly its activity bit. -/
def term (u r cost : Nat) (active : Bool) : Nat :=
  (u - active.toNat) + (r - cost)

theorem inactive {u r : Nat} (all : Opt E t) (rest : Opt (drop E x) a) :
    u + r - t ≤ term u r a false := by
  have := oneDrop all rest
  simp only [term, Bool.toNat_false]
  omega

/-- No distinctness hypothesis on the two colors. -/
theorem tight [DecidableEq C] {n l r p q : Nat} (all : Opt E t) (edge : E x y)
    (left : Opt (drop E x) a) (right : Opt (drop E y) b)
    (sizeL : n = l + r) (sizeR : n = p + q)
    (activeL : 0 < l) (activeR : 0 < p)
    (fitsL : a ≤ r) (fitsR : b ≤ q) :
    max (term l r a true) (term p q b true) = n - t := by
  have := activeEdge all edge left right
  simp only [term, Bool.toNat_true]
  omega

/-- Taking the minimum of all missing-pair terms and the baseline.
    The condition on equality allows the case of no active edge. -/
theorem allPairs (n t : Nat) (terms : List Nat)
    (lo : ∀ z ∈ terms, n - t ≤ z)
    (witness : t = 0 ∨ n - t ∈ terms) :
    terms.foldr min n = n - t := by
  have bound (zs : List Nat) (h : ∀ z ∈ zs, n - t ≤ z) :
      n - t ≤ zs.foldr min n ∧ zs.foldr min n ≤ n ∧
      ∀ z ∈ zs, zs.foldr min n ≤ z := by
    induction zs with
    | nil => simp
    | cons z zs ih =>
      have hz := h z (by simp)
      obtain ⟨hl, hu, rest⟩ := ih (fun w hw => h w (by simp [hw]))
      rw [List.foldr_cons]
      refine ⟨by omega, by omega, ?_⟩
      intro w hw
      rcases List.mem_cons.mp hw with e | hm
      · omega
      · have := rest w hm
        omega
  obtain ⟨hl, hu, h⟩ := bound terms lo
  rcases witness with e | mem
  · omega
  · exact Nat.le_antisymm (h _ mem) hl

#print axioms oneDrop
#print axioms activeEdge
#print axioms inactive
#print axioms tight
#print axioms allPairs

end OneSided
