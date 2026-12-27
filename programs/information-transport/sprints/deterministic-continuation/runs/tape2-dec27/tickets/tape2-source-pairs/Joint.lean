import Std

/- The probability count uses an injection: each rare seed can carry
   fresh bits in its target coordinates without changing its side data.
   The second part identifies one common word for all the machines. -/
namespace Joint

abbrev Word (I : Type) := I → Bool

section Count
variable {Outside Side Pat Extra Code : Type}

/-- After ordering the seed coordinates, A is the untouched part
    (including the side bits), B a slot for a short pattern code
    and C the remaining fresh bits. -/
structure Split (A B C : Type) where
  other : A
  slot : B
  rest : C

/-- At fixed descriptor the side string depends just on the untouched
    coordinates. If each small fiber can label the occurring target
    patterns with the short codes, a rare seed plus any extra string
    inject into one seed of the original size. -/
theorem packing
    (rare : Split Outside Code Extra → Prop)
    (side : Outside → Side)
    (target : Split Outside Code Extra → Pat)
    (label : Side → Pat → Code)
    (decode : ∀ u v, rare u → rare v →
      side u.other = side v.other →
      label (side u.other) (target u) = label (side v.other) (target v) →
      target u = target v)
    (visible : ∀ u v, u.other = v.other → target u = target v → u = v) :
    ∃ pack : {u // rare u} × Extra → Split Outside Code Extra,
      ∀ x y, pack x = pack y → x = y := by
  refine ⟨fun p => ⟨p.1.val.other, label (side p.1.val.other) (target p.1.val), p.2⟩, ?_⟩
  rintro ⟨⟨u,hu⟩,a⟩ ⟨⟨v,hv⟩,b⟩ h
  have same := congrArg Split.other h
  have codes := congrArg Split.slot h
  have hab := congrArg Split.rest h
  dsimp at same codes hab
  have eq := decode u v hu hv (congrArg side same) codes
  have huv := visible u v same eq
  cases huv
  cases hab
  rfl

/-- Every coordinate changed by the packing must be visible in
    the target slots, and none may be in a side slot. -/
theorem coordinates {I J K : Type} (a : J → I) (b : K → I)
    (free : I → Prop) (inside : ∀ i, free i → ∃ j, a j = i)
    (clear : ∀ k, ¬free (b k)) (x y : Word I)
    (agree : ∀ i, ¬free i → x i = y i) :
    x ∘ b = y ∘ b ∧ (x ∘ a = y ∘ a → x = y) := by
  refine ⟨funext (fun k => agree _ (clear k)), ?_⟩
  intro eq
  funext i
  by_cases u : free i
  · obtain ⟨j,rfl⟩ := inside i u
    exact congrFun eq j
  · exact agree i u

end Count

section Replace
variable {I M J T : Type}

/-- Disjoint interval choices, with an unchanged remainder. -/
def mix (owner : I → Option J) (base : Word I) (donor : J → Word I) : Word I :=
  fun i => match owner i with
    | none => base i
    | some j => donor j i

/-- One machine may not have consumed some of the input intervals.
    On visited tiles its chosen donor must agree off that donor's
    interval. Here 'pick' assigns at most one interval to each tile.
    Every changed word works simultaneously on all observed machines. -/
theorem common (owner : I → Option J) (base : Word I) (donor : J → Word I)
    (used : M → T → I → Prop) (pick : M → T → Option J)
    (take : ∀ m t i j, used m t i → owner i = some j → pick m t = some j)
    (side : ∀ m t i j, used m t i → pick m t = some j →
      owner i ≠ some j → donor j i = base i) :
    ∀ m t i, used m t i → mix owner base donor i =
      match pick m t with
      | none => base i
      | some j => donor j i := by
  intro m t i hu
  unfold mix
  cases ho : owner i with
  | some j => rw [take m t i j hu ho]
  | none =>
    cases hp : pick m t with
    | none => rfl
    | some j => exact (side m t i j hu hp (by simp [ho])).symm

/-- Distinct choices for any one interval give distinct complete
    input words. This is the injection used against the catalogue. -/
theorem patterns {P : J → Type}
    (owner : I → Option J) (base : Word I) (donor : ∀ j, P j → Word I)
    (dist : ∀ j (a b : P j), (∀ i, owner i = some j → donor j a i = donor j b i) → a = b)
    (a b : ∀ j, P j)
    (eq : mix owner base (fun j => donor j (a j)) =
          mix owner base (fun j => donor j (b j))) : a = b := by
  funext j
  apply dist
  intro i h
  simpa [mix, h] using congrFun eq i

end Replace

section Spans

/-- Two overlapping intervals both meeting a tile must have some
    common cell on that tile. Coordinates may be negative. -/
theorem hit (a b c d s t : Int)
    (ab : a ≤ b) (cd : c ≤ d) (st : s ≤ t) (ac : a ≤ d) (ca : c ≤ b)
    (at1 : a ≤ t) (at2 : s ≤ b) (ct1 : c ≤ t) (ct2 : s ≤ d) :
    ∃ x, a ≤ x ∧ x ≤ b ∧ c ≤ x ∧ x ≤ d ∧ s ≤ x ∧ x ≤ t := by
  exact ⟨max a (max c s), by omega⟩

/-- The full tile lies inside the intersection enlarged by its width. -/
theorem enlarge (a b c d s t w : Int)
    (ab : a ≤ b) (cd : c ≤ d) (st : s ≤ t) (ac : a ≤ d) (ca : c ≤ b)
    (at1 : a ≤ t) (at2 : s ≤ b) (ct1 : c ≤ t) (ct2 : s ≤ d)
    (len : t-s+1 ≤ w) : max a c - w ≤ s ∧ t ≤ min b d + w := by
  obtain ⟨x,hx⟩ := hit a b c d s t ab cd st ac ca at1 at2 ct1 ct2
  omega
end Spans

#print axioms packing
#print axioms coordinates
#print axioms common
#print axioms patterns
#print axioms hit
#print axioms enlarge

end Joint
