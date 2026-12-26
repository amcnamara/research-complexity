import Std

/-!
Exchange step for simultaneous positive interval tests.
The draw and the interpolation estimates are separate calculations.
-/
namespace Adjacent.Mask

variable {ι : Type}

/-- A greedy step removes all positions of the selected mask.
Whenever a fixed mask remains admissible, the step consumes at least
its current count. -/
inductive Greedy (family : List (ι → Bool)) : Nat → List ι → List ι → Prop where
  | done (p : List ι) : Greedy family 0 p p
  | step {s : Nat} {p q : List ι} {f : ι → Bool}
      (best : ∀ g ∈ family, (p.filter g).length ≤ (p.filter f).length)
      (tail : Greedy family s (p.filter (fun x => !(f x))) q) :
      Greedy family (s+1) p q

theorem below {family : List (ι → Bool)} {s : Nat} {p q : List ι}
    (e : Greedy family s p q) : q.Sublist p := by
  induction e with
  | done => exact List.Sublist.refl _
  | step _ _ ih => exact ih.trans (List.filter_sublist)

theorem split (f : ι → Bool) (p : List ι) :
    (p.filter f).length + (p.filter (fun x => !(f x))).length = p.length := by
  induction p with
  | nil => rfl
  | cons i p ih =>
    cases e : f i <;> simp [List.filter_cons,e] <;> omega

theorem remaining {family : List (ι → Bool)} {s : Nat} {p q z : List ι}
    (e : Greedy family s p q) (sz : z.Sublist q)
    (g : ι → Bool) (hg : g ∈ family) :
    s * (z.filter g).length + q.length ≤ p.length := by
  induction e with
  | done => simp
  | @step s p q f best tail ih =>
    have a := ih sz
    have b := (sz.trans ((below tail).trans List.filter_sublist)).filter g
    have t := Nat.le_trans b.length_le (best g hg)
    have v := split f p
    rw [Nat.succ_mul]
    omega

/-- Each active clip either fires above its interval or has a true
masked witness. In the second case the mask avoids the essential set. -/
theorem keep {low len d before after added : Nat} {hot : Prop}
    (span : len ≤ d)
    (active : low + len ≤ before ∨ (low ≤ before ∧ hot))
    (inside : hot → d+1 ≤ added)
    (automatic : low + len ≤ before → 1 ≤ added)
    (exchange : before + added ≤ after + 1) :
    low + len ≤ after := by
  rcases active with h | ⟨h,t⟩
  · have := automatic h
    omega
  · have := inside t
    omega

/-- A shared positive proof leaves the output true if every retained
leaf remains true. Proof edges may reuse the same underlying gate. -/
inductive Proof (value : ι → Bool) : (ι → Bool) → Prop where
  | leaf (f : ι → Bool) (h : ∀ x, value x → f x) : Proof value f
  | both {f g} : Proof value f → Proof value g → Proof value (fun x => f x && g x)
  | left {f} (g : ι → Bool) : Proof value f → Proof value (fun x => f x || g x)
  | right {g} (f : ι → Bool) : Proof value g → Proof value (fun x => f x || g x)

theorem transport {v f : ι → Bool} (p : Proof v f) (x : ι) (h : v x) :
    f x = true := by
  induction p with
  | leaf _ t => exact t x h
  | both _ _ e d => simp [e,d]
  | left _ _ e => simp [e]
  | right _ _ e => simp [e]

#print axioms remaining
#print axioms keep
#print axioms transport
end Adjacent.Mask
