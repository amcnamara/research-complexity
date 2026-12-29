import Std

/-! Certificate costs of a monotone description. A variable is one switch
between a coherent positive and top. The list may include repetitions.
At a gate, a = true means OR, a = false means AND. -/
namespace FormulaFront

inductive Expr (ι : Type) where
  | var (i : ι)
  | fixed (v : Bool)
  | gate (a : Bool) (left right : Expr ι)

variable {ι : Type}

def Expr.cost : Expr ι → Nat
  | .var _ => 1
  | .fixed _ => 0
  | .gate _ l r => l.cost + r.cost

def Expr.read : Expr ι → (ι → Bool) → Bool
  | .var i, x => x i
  | .fixed v, _ => v
  | .gate a l r, x => if l.read x = a then a else r.read x

def Forces (f : Expr ι) (b : Bool) (s : List ι) : Prop :=
  ∀ x, (∀ i ∈ s, x i = b) → f.read x = b

def Pair (f : Expr ι) : Prop :=
  ∃ s : Bool → List ι, (∀ b, Forces f b (s b)) ∧
    (s false).length * (s true).length ≤ f.cost

theorem inheritPair {f g : Expr ι} (h : ∀ x, g.read x = f.read x)
    (hsize : f.cost ≤ g.cost) (p : Pair f) : Pair g := by
  obtain ⟨s, hs, cost⟩ := p
  exact ⟨s, fun b x h' => (h x).trans (hs b x h'), Nat.le_trans cost hsize⟩

theorem combine {l r : Expr ι} (a : Bool) (pl : Pair l) (pr : Pair r) :
    Pair (.gate a l r) := by
  obtain ⟨s, hs, cl⟩ := pl
  obtain ⟨t, ht, cr⟩ := pr
  let u := if (s a).length ≤ (t a).length then s a else t a
  let v := s (!a) ++ t (!a)
  have hu : Forces (.gate a l r) a u := by
    intro x hx
    unfold u at hx
    split at hx
    · simp [Expr.read, hs a x hx]
    · simp [Expr.read, ht a x hx]
  have hv : Forces (.gate a l r) (!a) v := by
    intro x hx
    have h1 := hs (!a) x (fun i hi => hx i (List.mem_append_left _ hi))
    have h2 := ht (!a) x (fun i hi => hx i (List.mem_append_right _ hi))
    cases a <;> simp_all [Expr.read]
  have hlen : u.length ≤ (s a).length ∧ u.length ≤ (t a).length := by
    unfold u
    split <;> omega
  have hprod : u.length * v.length ≤ l.cost + r.cost := by
    unfold v
    rw [List.length_append, Nat.mul_add]
    apply Nat.add_le_add
    · apply Nat.le_trans (Nat.mul_le_mul_right _ hlen.1)
      cases a
      · exact cl
      · rw [Nat.mul_comm]
        exact cl
    · apply Nat.le_trans (Nat.mul_le_mul_right _ hlen.2)
      cases a
      · exact cr
      · rw [Nat.mul_comm]
        exact cr
  refine ⟨fun b => if b = a then u else v, ?_, ?_⟩
  · intro b
    cases a <;> cases b <;> first | exact hu | exact hv
  · cases a
    · exact hprod
    · rw [Nat.mul_comm]
      exact hprod

theorem alternatives (f : Expr ι) : (∃ b, ∀ x, f.read x = b) ∨ Pair f := by
  induction f with
  | fixed b => exact .inl ⟨b, fun _ => rfl⟩
  | var i =>
    exact .inr ⟨fun _ => [i], fun _ _ h => h i (by simp), Nat.le_refl 1⟩
  | gate a l r il ir =>
    rcases il with ⟨b, h⟩ | pl
    · by_cases eq : b = a
      · exact .inl ⟨a, fun x => by simp [Expr.read, h, eq]⟩
      have he : ∀ x, (Expr.gate a l r).read x = r.read x :=
        fun x => by simp [Expr.read, h, eq]
      rcases ir with ⟨d, hd⟩ | pr
      · exact .inl ⟨d, fun x => (he x).trans (hd x)⟩
      exact .inr (inheritPair he (Nat.le_add_left ..) pr)
    rcases ir with ⟨b, h⟩ | pr
    · by_cases eq : b = a
      · exact .inl ⟨a, fun x => by simp [Expr.read, h, eq]⟩
      have he : ∀ x, (Expr.gate a l r).read x = l.read x := by
        intro x
        rw [Expr.read, h]
        cases a <;> cases b <;> cases l.read x <;> simp_all
      exact .inr (inheritPair he (Nat.le_add_right ..) pl)
    exact .inr (combine a pl pr)

/-- Take t to be the floor of the square root of the remaining budget.
Constants after substitution require no new pins. -/
theorem cheap (f : Expr ι) (t : Nat) (small : f.cost < (t+1)*(t+1)) :
    ∃ b s, Forces f b s ∧ s.length ≤ t := by
  rcases alternatives f with ⟨b, h⟩ | ⟨s, hs, hsize⟩
  · exact ⟨b, [], fun x _ => h x, Nat.zero_le _⟩
  by_cases h0 : (s false).length ≤ t
  · exact ⟨false, _, hs false, h0⟩
  by_cases h1 : (s true).length ≤ t
  · exact ⟨true, _, hs true, h1⟩
  have := Nat.mul_le_mul (Nat.lt_of_not_le h0) (Nat.lt_of_not_le h1)
  exact False.elim (Nat.not_le_of_lt small (Nat.le_trans this hsize))

#print axioms combine
#print axioms alternatives
#print axioms cheap

end FormulaFront
