import Marked

/-! Charge repeated uses and the boundary of marked nonpure wires on one slice.
    "outer" will be the marked pure vertices. No fan-out bound is imposed. -/
namespace Guarded
open LateBlock
variable {α β : Type} {v : Values α} {inputs : List Nat} {xs : List Node}
    (s : β → α) (t : α)

noncomputable def rootCharge (v : Values α) (s : β → α) (t : α) (g : Node) : Bool :=
  marked v s t g.name && decide (nPins v s t g < 2)

noncomputable def reuse (v : Values α) (s : β → α) (t : α)
    (inputs : List Nat) (xs : List Node) :=
  (xs.flatMap pins).countP (marked v s t) - (ids inputs xs).countP (marked v s t)

/-- Outgoing edges from marks outside the pure part into unmarked gates. -/
noncomputable def boundary (v : Values α) (s : β → α) (t : α)
    (outer : Nat → Bool) (g : Node) : Nat :=
  if marked v s t g.name then 0 else nPins v s t g - (pins g).countP outer

theorem coversUsed (p : Nat → Bool) (distinct : (ids inputs xs).Nodup)
    (used : ∀ i ∈ ids inputs xs, p i = true → i ∈ xs.flatMap pins) :
    (ids inputs xs).countP p ≤ (xs.flatMap pins).countP p := by
  have sub : ∀ i ∈ (ids inputs xs).filter p, i ∈ (xs.flatMap pins).filter p := by
    intro i hi
    obtain ⟨mem,m⟩ := List.mem_filter.mp hi
    exact List.mem_filter.mpr ⟨used i mem m,m⟩
  have count := sizeSub (List.Pairwise.filter _ distinct) sub
  simpa only [List.countP_eq_length_filter] using count

theorem localRoot (g : Node) (eq : v g.name = gate g.op (v g.a) (v g.b)) :
    nPins v s t g + (if rootCharge v s t g then 1 else 0) ≤
    saved v s g + (if marked v s t g.name then 1 else 0) := by
  have one := localCount v s t g eq
  by_cases h : nPins v s t g = 0
  · simp [rootCharge,h]
  · have same : rootCharge v s t g = bonus v s t g := by
      have iff : nPins v s t g < 2 ↔ nPins v s t g = 1 := by omega
      simp [rootCharge,bonus,iff,Bool.and_comm]
    rw [same]
    exact one

theorem rootSum (ok : Ordered v inputs xs) :
    (xs.flatMap pins).countP (marked v s t) + xs.countP (rootCharge v s t) ≤
    savings v s xs + (xs.map Node.name).countP (marked v s t) := by
  induction ok with
  | nil => simp [savings]
  | @add xs g _ _ _ _ eq ih =>
    have per := localRoot s t g eq
    unfold nPins at per
    simp only [savings,List.flatMap_cons,List.countP_append,List.map_cons,
      List.sum_cons,List.countP_cons] at ih ⊢
    omega

/-- Any subgroup of marked wires with at least one use per member. -/
theorem subsetPins (p : Nat → Bool) (sub : ∀ i, p i = true → marked v s t i = true)
    (l : List Nat) : l.countP p ≤ l.countP (marked v s t) := by
  induction l with
  | nil => simp
  | cons i l ih =>
    cases hi : p i
    · simp only [List.countP_cons,hi]; split <;> simp_all <;> omega
    · simp [hi,sub _ hi,ih]

theorem localBoundary (p : Nat → Bool) (sub : ∀ i, p i = true → marked v s t i = true)
    (g : Node) (eq : v g.name = gate g.op (v g.a) (v g.b))
    (closed : (pins g).countP p = 2 → p g.name = true) :
    (pins g).countP p + boundary v s t p g ≤
    saved v s g + (if p g.name then 1 else 0) := by
  have le := subsetPins s t p sub (pins g)
  change (pins g).countP p ≤ nPins v s t g at le
  have one := localCount v s t g eq
  by_cases high : marked v s t g.name = true
  · simp [boundary,high]
    simp only [high,if_true] at one
    have max : nPins v s t g ≤ 2 := by
      cases o : g.op <;> cases a : marked v s t g.a <;> cases b : marked v s t g.b <;>
        simp [nPins,pins,o,a,b]
    by_cases two : (pins g).countP p = 2
    · simp only [closed two,if_true]
      omega
    · by_cases n : nPins v s t g = 1
      · simp [bonus,n,high] at one
        omega
      · omega
  · simp [boundary,high]
    simp [high] at one
    omega

theorem boundarySum (ok : Ordered v inputs xs) (p : Nat → Bool)
    (sub : ∀ i, p i = true → marked v s t i = true)
    (closed : ∀ g ∈ xs, (pins g).countP p = 2 → p g.name = true) :
    (xs.flatMap pins).countP p + (xs.map (boundary v s t p)).sum ≤
    savings v s xs + (xs.map Node.name).countP p := by
  induction ok with
  | nil => simp [savings]
  | @add xs g _ _ _ _ eq ih =>
    have per := localBoundary s t p sub g eq (closed g (by simp))
    have tail := ih (fun g h => closed g (by simp [h]))
    simp only [savings,List.flatMap_cons,List.countP_append,List.map_cons,
      List.sum_cons,List.countP_cons] at tail ⊢
    omega

/-- Both the D+E and the exiting-edge charges fit the same budget. -/
theorem sharedBound {P : Wire β → Prop} {c i : Nat}
    (ok : Ordered v inputs xs) (distinct : (ids inputs xs).Nodup)
    (used : ∀ j ∈ ids inputs xs, marked v s t j = true → j ∈ xs.flatMap pins)
    (prim : ∀ j ∈ inputs, Has P [] (v j ∘ s)) (out : i ∈ ids inputs xs)
    (lower : Lower P (v i ∘ s) c)
    (p : Nat → Bool) (sub : ∀ j, p j = true → marked v s t j = true)
    (closed : ∀ g ∈ xs, (pins g).countP p = 2 → p g.name = true)
    (raw : inputs.countP p = inputs.countP (marked v s t)) :
    c + inputs.countP p + max
      (xs.countP (rootCharge v s t) + reuse v s t inputs xs)
      (xs.map (boundary v s t p)).sum ≤ xs.length := by
  obtain ⟨ys,tr,read,size⟩ := projectTrace s P ok prim
  have budget := lower ys.length ⟨ys,tr,read _ out,rfl⟩
  have hits := coversUsed (marked v s t) distinct used
  have outer := coversUsed p distinct (fun j h m => used j h (sub _ m))
  have cost := rootSum s t ok
  have edge := boundarySum s t ok p sub closed
  simp only [reuse,ids,List.countP_append] at hits outer ⊢
  omega

#print axioms Guarded.sharedBound
end Guarded
