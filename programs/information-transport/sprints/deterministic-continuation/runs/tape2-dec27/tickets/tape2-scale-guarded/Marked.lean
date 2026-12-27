import Loss

/-! Gate loss from wires marked at a common marker and constant on
    a (possibly different) slice. The ledger is on physical wire
    indices, even when some of their Boolean signals agree. -/
namespace Guarded
open LateBlock

structure Node where
  name : Nat
  a : Nat
  b : Nat
  op : Op

def pins (g : Node) : List Nat :=
  match g.op with
  | .inv => [g.a]
  | _ => [g.a,g.b]

def ids (inputs : List Nat) (xs : List Node) := xs.map Node.name ++ inputs

variable {α β : Type}
abbrev Values (α : Type) := Nat → Wire α

inductive Ordered (v : Values α) (inputs : List Nat) : List Node → Prop where
  | nil : Ordered v inputs []
  | add {xs : List Node} {g : Node} : Ordered v inputs xs →
      g.a ∈ ids inputs xs → g.b ∈ ids inputs xs → (g.op = .inv → g.a = g.b) →
      v g.name = gate g.op (v g.a) (v g.b) → Ordered v inputs (g :: xs)

variable (v : Values α) (s : β → α) (t : α)

open Classical in
noncomputable def marked (i : Nat) : Bool :=
  decide (K (v i ∘ s) ∧ v i t = true)

theorem marked_iff (i : Nat) :
    marked v s t i = true ↔ K (v i ∘ s) ∧ v i t = true := by
  classical
  simp [marked]

noncomputable def nPins (g : Node) := (pins g).countP (marked v s t)

noncomputable def bonus (g : Node) : Bool :=
  decide (nPins v s t g = 1) && marked v s t g.name

noncomputable def saved (g : Node) : Nat := skip (v g.a ∘ s) (v g.b ∘ s)
noncomputable def savings (xs : List Node) : Nat := (xs.map (saved v s)).sum

/-- A binary gate with both pins marked also has marked output. -/
theorem both (g : Node) (eq : v g.name = gate g.op (v g.a) (v g.b))
    (h : nPins v s t g = 2) : marked v s t g.name = true := by
  have k : (g.op = .conj ∨ g.op = .disj) ∧
      marked v s t g.a = true ∧ marked v s t g.b = true := by
    cases o : g.op <;> cases a : marked v s t g.a <;> cases b : marked v s t g.b <;>
      simp [nPins,pins,o,a,b] at h ⊢
  obtain ⟨op, left, right⟩ := k
  obtain ⟨⟨i,hi⟩,mi⟩ := (marked_iff v s t _).mp left
  obtain ⟨⟨j,hj⟩,mj⟩ := (marked_iff v s t _).mp right
  rw [marked_iff,eq,restrictGate,hi,hj]
  rcases op with o|o <;> rw [o] <;> exact ⟨⟨_,rfl⟩,by simp [gate,mi,mj]⟩

/-- The critical OR has a high first pin on the slice. The companion
    pin is low at the one-bit-flip witness, on the high side. -/
theorem criticalOr (g : Node) (o : g.op = .disj)
    (eq : v g.name = gate g.op (v g.a) (v g.b))
    (high : v g.a ∘ s = fun _ => true) (mark : v g.a t = true)
    (low : v g.b t = false) : bonus v s t g = true := by
  have l : marked v s t g.a = true := (marked_iff v s t _).mpr ⟨⟨true,high⟩,mark⟩
  have r : marked v s t g.b = false := by
    apply Bool.eq_false_iff.mpr
    intro h
    have e := ((marked_iff v s t _).mp h).2
    simp [low] at e
  have out : marked v s t g.name = true := by
    rw [marked_iff,eq,restrictGate,high,o]
    exact ⟨⟨true,by funext x; simp [gate]⟩,by simp [gate,mark]⟩
  simp [bonus,nPins,pins,o,l,r,out]

theorem localCount (g : Node) (eq : v g.name = gate g.op (v g.a) (v g.b)) :
    nPins v s t g + (if bonus v s t g then 1 else 0) ≤
      saved v s g + (if marked v s t g.name then 1 else 0) := by
  have bound : nPins v s t g ≤ 2 := by
    cases o : g.op <;> cases a : marked v s t g.a <;> cases b : marked v s t g.b <;>
      simp [nPins,pins,o,a,b]
  by_cases pos : 0 < nPins v s t g
  · obtain ⟨i,hi,mi⟩ := List.countP_pos_iff.mp pos
    have member : i = g.a ∨ i = g.b := by
      cases o : g.op <;> simp [pins,o] at hi <;> simp [hi]
    have loss : saved v s g = 1 := by
      have con := ((marked_iff v s t _).mp mi).1
      apply skipK
      rcases member with rfl|rfl
      · exact .inl con
      · exact .inr con
    rw [loss]
    by_cases two : nPins v s t g = 2
    · simp [bonus,two,both v s t g eq two]
    · have one : nPins v s t g = 1 := by omega
      simp [bonus,one]
  · have zero : nPins v s t g = 0 := by omega
    simp [bonus,zero]

variable {v} {inputs : List Nat} {xs : List Node}

theorem sumCount (ok : Ordered v inputs xs) :
    (xs.flatMap pins).countP (marked v s t) + xs.countP (bonus v s t) ≤
    savings v s xs + (xs.map Node.name).countP (marked v s t) := by
  induction ok with
  | nil => simp [savings]
  | @add xs g _ _ _ _ eq ih =>
    have localBound := localCount v s t g eq
    unfold nPins at localBound
    simp only [savings,List.flatMap_cons,List.countP_append,List.map_cons,
      List.sum_cons,List.countP_cons] at ih ⊢
    omega

theorem sizeSub {as bs : List Nat} (distinct : as.Nodup)
    (subset : ∀ i ∈ as, i ∈ bs) : as.length ≤ bs.length := by
  induction as generalizing bs with
  | nil => simp
  | cons a as ih =>
    obtain ⟨fresh,tail⟩ := List.nodup_cons.mp distinct
    have found := subset a (by simp)
    have sub : ∀ i ∈ as, i ∈ bs.erase a := by
      intro i hi
      have diff : i ≠ a := by rintro rfl; contradiction
      exact (List.mem_erase_of_ne diff).mpr (subset _ (by simp [hi]))
    have bound := ih tail sub
    have nz : 0 < bs.length := List.length_pos_of_mem found
    rw [List.length_erase_of_mem found] at bound
    simp only [List.length_cons]
    omega

theorem pinCount (ok : Ordered v inputs xs) (distinct : (ids inputs xs).Nodup)
    (used : ∀ i ∈ ids inputs xs, marked v s t i = true → i ∈ xs.flatMap pins) :
    inputs.countP (marked v s t) + xs.countP (bonus v s t) ≤ savings v s xs := by
  have sub : ∀ i ∈ (ids inputs xs).filter (marked v s t),
      i ∈ (xs.flatMap pins).filter (marked v s t) := by
    intro i hi
    obtain ⟨mem,m⟩ := List.mem_filter.mp hi
    exact List.mem_filter.mpr ⟨used i mem m,m⟩
  have count := sizeSub (List.Pairwise.filter _ distinct) sub
  rw [← List.countP_eq_length_filter,← List.countP_eq_length_filter,
    ids,List.countP_append] at count
  have price := sumCount s t ok
  omega

/-- The actual slice computation, keeping all surviving wires available.
    The removed count comes from the same ordered trace as the pin count. -/
theorem projectTrace (P : Wire β → Prop) (ok : Ordered v inputs xs)
    (prim : ∀ i ∈ inputs, Has P [] (v i ∘ s)) :
    ∃ ys, Trace P ys ∧ (∀ i ∈ ids inputs xs, Has P ys (v i ∘ s)) ∧
      ys.length + savings v s xs = xs.length := by
  induction ok with
  | nil => exact ⟨[],.nil,prim,rfl⟩
  | @add xs g _ ha hb unary eq ih =>
    obtain ⟨ys,tr,read,len⟩ := ih
    obtain ⟨zs,next,out,old,size⟩ := extend (o := g.op) tr (read _ ha) (read _ hb)
      (fun hn => by rw [unary hn])
    refine ⟨zs,next,?_,?_⟩
    · intro i hi
      change i ∈ g.name :: ids inputs xs at hi
      rcases List.mem_cons.mp hi with rfl|mem
      · rw [eq,restrictGate]
        exact out
      · exact old _ (read i mem)
    · simp only [savings,List.map_cons,List.sum_cons,List.length_cons] at len ⊢
      unfold saved at *
      omega

theorem charge {P : Wire β → Prop} {c i : Nat}
    (ok : Ordered v inputs xs) (distinct : (ids inputs xs).Nodup)
    (used : ∀ j ∈ ids inputs xs, marked v s t j = true → j ∈ xs.flatMap pins)
    (prim : ∀ j ∈ inputs, Has P [] (v j ∘ s)) (out : i ∈ ids inputs xs)
    (lower : Lower P (v i ∘ s) c) :
    c + inputs.countP (marked v s t) + xs.countP (bonus v s t) ≤ xs.length := by
  obtain ⟨ys,tr,read,size⟩ := projectTrace s P ok prim
  have bound := lower ys.length ⟨ys,tr,read _ out,rfl⟩
  have count := pinCount s t ok distinct used
  omega

theorem shorter {ns : List Nat} (rep : ¬ ns.Nodup) :
    ∃ ms : List Nat, ms.length < ns.length ∧ ∀ i ∈ ns, i ∈ ms := by
  induction ns with
  | nil => simp at rep
  | cons i ns ih =>
    by_cases old : i ∈ ns
    · exact ⟨ns,by simp,fun j hj => (List.mem_cons.mp hj).elim
        (fun eq => eq.symm ▸ old) id⟩
    · have no : ¬ns.Nodup := fun e => rep (List.nodup_cons.mpr ⟨old,e⟩)
      obtain ⟨ms,lt,keep⟩ := ih no
      refine ⟨i::ms,by simpa using lt,?_⟩
      intro k hk
      exact List.mem_cons.mpr ((List.mem_cons.mp hk).imp_right (keep k))

/-- At a saturated lower bound even two uses of the same marked
    signal at different pins are excluded. -/
theorem uniquePins {P : Wire β → Prop} {c i : Nat}
    (ok : Ordered v inputs xs) (distinct : (ids inputs xs).Nodup)
    (used : ∀ j ∈ ids inputs xs, marked v s t j = true → j ∈ xs.flatMap pins)
    (prim : ∀ j ∈ inputs, Has P [] (v j ∘ s)) (out : i ∈ ids inputs xs)
    (lower : Lower P (v i ∘ s) c)
    (tight : xs.length ≤ c + inputs.countP (marked v s t) + xs.countP (bonus v s t)) :
    ((xs.flatMap pins).filter (marked v s t)).Nodup := by
  apply Classical.byContradiction
  intro dup
  obtain ⟨ms,lt,keep⟩ := shorter dup
  have sub : ∀ i ∈ (ids inputs xs).filter (marked v s t), i ∈ ms := by
    intro j hj
    obtain ⟨mem,m⟩ := List.mem_filter.mp hj
    exact keep j (List.mem_filter.mpr ⟨used j mem m,m⟩)
  have count := sizeSub (List.Pairwise.filter _ distinct) sub
  rw [← List.countP_eq_length_filter,ids,List.countP_append] at count
  rw [← List.countP_eq_length_filter] at lt
  obtain ⟨ys,tr,read,size⟩ := projectTrace s P ok prim
  have bound := lower ys.length ⟨ys,tr,read _ out,rfl⟩
  have price := sumCount s t ok
  omega

#print axioms Guarded.uniquePins
#print axioms Guarded.criticalOr
#print axioms Guarded.pinCount
#print axioms Guarded.projectTrace
#print axioms Guarded.charge
end Guarded
