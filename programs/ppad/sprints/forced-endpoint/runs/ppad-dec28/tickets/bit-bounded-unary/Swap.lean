import Single

namespace SingleUse
variable {I J B : Type} [DecidableEq J]
abbrev Batch (I J B : Type) := List (V I J B × Site I J B)

structure Tree (I J B : Type) where
  first : Batch I J B
  next : List Bool → Batch I J B

variable (T : Tree I J B) (x : Rows I J B)

def responses (q : Batch I J B) := q.map (fun a => probe x a.1 a.2)
def tests := T.first ++ T.next (responses x T.first)
def trace := (responses x T.first, responses x (T.next (responses x T.first)))
def cell (i : I) (b : B) := ∀ v, (v, Site.p (.r (pos x i))) ∈ tests T x →
  v.w (x.γ i) = v.w b

/-- All that matters about the middle table for selection of the last list. -/
def sameFirst (y : Rows I J B) :=
  ∀ v b, (v, Site.s (.w b)) ∈ T.first → v.r (x.β b) = v.r (y.β b)

theorem projected (y : Rows I J B) (sign : x.sign = y.sign) (addr : x.γ = y.γ)
    (seen : sameFirst T x y) : tests T x = tests T y ∧ cell T x = cell T y := by
  have e : responses x T.first = responses y T.first := by
    apply List.map_congr_left
    rintro ⟨v, t⟩ h
    cases t with
    | s j =>
      cases j with
      | w b => exact seen v b h
      | _ => simp [probe, s, readBit, live, sign]
    | p j =>
      cases j <;> simp [probe, p, readBit, live, sign, addr]
  have eq : tests T x = tests T y := by rw [tests, tests, e]
  exact ⟨eq, by unfold cell; simp only [eq, pos, sign, addr]⟩

section
variable [DecidableEq I]

def change (i : I) (b : B) : Rows I J B :=
  { x with γ := fun j => if j = i then b else x.γ j }

theorem publicData (i : I) (b : B) (t : Site I J B) :
    bit0 (change x i b) t = bit0 x t ∧
    (name (change x i b) t).isSome = (name x t).isSome := by
  cases t with
  | s j => cases j <;> exact ⟨rfl, rfl⟩
  | p j => cases j <;> exact ⟨rfl, rfl⟩

omit [DecidableEq J] in
theorem allowed (i : I) (b : B) (inj : legal x) (unused : ∀ j, x.γ j ≠ b) :
    legal (change x i b) := by
  refine ⟨inj.1, ?_⟩
  intro j k h
  simp only [change] at h
  split at h <;> split at h
  · exact (by assumption : j = i).trans (by assumption : k = i).symm
  · exact False.elim (unused k h.symm)
  · exact False.elim (unused j h)
  · exact inj.2 h

theorem snap (i : I) (b : B) (f : I → I) (ok : intact x f)
    (dark : live x (x.β b) = false) : broken (change x i b) f i := by
  refine ⟨ok.1, ?_, ?_⟩
  · simp [dest, change, live] at dark ⊢
    exact dark
  · intro j hj
    rw [← ok.2 j]
    simp only [dest, change, if_neg hj]
    rfl

theorem indistinguishable (i : I) (b : B) (hc : cell T x i b) :
    trace T x = trace T (change x i b) := by
  let y := change x i b
  have atTest (v : V I J B) (t : Site I J B) (h : (v, t) ∈ tests T x) :
      probe x v t = probe y v t := by
    cases t with
    | s j => cases j <;> rfl
    | p j =>
      cases j with
      | r z =>
        by_cases hz : live x z = true
        · have e : live y z = true := hz
          simp only [probe, p, readBit, hz, e, if_true]
          simp only [y, change]
          by_cases hi : z.1 = i
          · have atPos := (live_eq x hz).trans (congrArg (pos x) hi)
            have test := hc v (atPos ▸ h)
            simpa [hi] using test
          · simp [hi]
        · have e : live y z ≠ true := hz
          simp [probe, p, readBit, hz, e]
      | _ => rfl
  have e1 : responses x T.first = responses y T.first := by
    apply List.map_congr_left
    rintro ⟨v,t⟩ h
    exact atTest v t (List.mem_append_left _ h)
  have e2 : responses x (T.next (responses x T.first)) =
      responses y (T.next (responses x T.first)) := by
    apply List.map_congr_left
    rintro ⟨v,t⟩ h
    exact atTest v t (List.mem_append_right _ h)
  change trace T x = trace T y
  unfold trace
  rw [e2, e1]

def promised (c : B) (colour : Bool) :=
  single x ∧ valid x ∧ ∃ v, v.w c = colour ∧ ∀ a, endpoint x a ↔ a = v

theorem pair (f : I → I) (o i : I) (b : B) (inj : legal x) (ok : intact x f)
    (unused : ∀ j, x.γ j ≠ b) (dark : live x (x.β b) = false) (hc : cell T x i b) :
    let y := change x i b
    promised x (x.γ o) true ∧ promised y (x.γ o) false ∧ trace T x = trace T y ∧
    ∀ t, bit0 y t = bit0 x t ∧ (name y t).isSome = (name x t).isSome := by
  letI : Nonempty I := ⟨o⟩
  have redCase := red x ok o
  have blueCase := blue _ (snap x i b f ok dark) (x.γ o)
  exact ⟨⟨one x inj, source x, _, redCase.2⟩,
    ⟨one _ (allowed x i b inj unused), source _, _, blueCase.2⟩,
    indistinguishable T x i b hc, publicData x i b⟩

end
#print axioms projected
#print axioms allowed
#print axioms snap
#print axioms indistinguishable
#print axioms pair
end SingleUse
