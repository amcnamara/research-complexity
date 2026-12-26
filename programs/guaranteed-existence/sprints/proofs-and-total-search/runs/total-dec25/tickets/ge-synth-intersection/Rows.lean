import Std

/-!
One input pair, after checking actual proposals. A is the PLS successor
relation. B is the PPADS partial injection from k+1 slots to k slots.
Slots are numbered from zero. Edges are considered only between Live nodes.
-/
namespace Rows

abbrev Rel := Nat → Nat → Prop

def FunRel (A : Rel) : Prop := ∀ {i j t}, A i j → A i t → j = t
def InjRel (B : Rel) : Prop := ∀ {i j t}, B i t → B j t → i = j

structure Node where
  v : Nat
  r : Nat
  i : Nat

variable {n k : Nat} {A B : Rel}

def Live (n k : Nat) (x : Node) : Prop :=
  x.v < n ∧ k ≤ x.r ∧ x.r ≤ (n+1)*k ∧ x.i < x.r

def Shrink (k : Nat) (B : Rel) (i j : Nat) : Prop :=
  (i ≤ k ∧ j < k ∧ B i j) ∨ (k < i ∧ i = j+1)

def Step (n k : Nat) (A B : Rel) (x y : Node) : Prop :=
  (k < x.r ∧ x.v = y.v ∧ x.r = y.r+1 ∧ Shrink k B x.i y.i) ∨
  (x.r = k ∧ y.r = (n+1)*k ∧ A x.v y.v ∧ y.i = x.v*k + x.i)

theorem uniqueNext (fa : FunRel A) (fb : FunRel B) {x y z : Node}
    (hy : Step n k A B x y) (hz : Step n k A B x z) : y = z := by
  have h : y.v = z.v ∧ y.r = z.r ∧ y.i = z.i := by
    rcases hy with ⟨_, _, _, h⟩ | ⟨_, _, a, _⟩ <;>
      rcases hz with ⟨_, _, _, h'⟩ | ⟨_, _, a', _⟩
    · rcases h with ⟨_, _, b⟩ | ⟨_, _⟩ <;>
        rcases h' with ⟨_, _, b'⟩ | ⟨_, _⟩
      · have := fb b b'
        omega
      all_goals omega
    · omega
    · omega
    · have := fa a a'
      omega
  cases y; cases z; simp_all only [Node.mk.injEq]

private theorem band {x v i : Nat} (h : x < v) (hi : i < k) : x*k + i < v*k := by
  have hm := Nat.mul_le_mul_right k (show x+1 ≤ v from h)
  rw [Nat.succ_mul] at hm
  omega

theorem uniquePrior (ib : InjRel B) {x y z : Node}
    (hx : Live n k x) (hy : Live n k y)
    (ex : Step n k A B x z) (ey : Step n k A B y z) : x = y := by
  obtain ⟨_, _, _, _⟩ := hx
  obtain ⟨_, _, _, _⟩ := hy
  have h : x.v = y.v ∧ x.r = y.r ∧ x.i = y.i := by
    rcases ex with ⟨_, _, _, s⟩ | ⟨_, _, _, _⟩ <;>
      rcases ey with ⟨_, _, _, t⟩ | ⟨_, _, _, _⟩
    · rcases s with ⟨_, _, b⟩ | ⟨_, _⟩ <;>
        rcases t with ⟨_, _, b'⟩ | ⟨_, _⟩
      · have := ib b b'
        omega
      all_goals omega
    · omega
    · omega
    · have eq : x.v = y.v := by
        rcases Nat.lt_trichotomy x.v y.v with h | h | h
        · have := band h (show x.i < k by omega)
          omega
        · exact h
        · have := band h (show y.i < k by omega)
          omega
      have he : x.v*k = y.v*k := congrArg (fun q => q*k) eq
      omega
  cases x; cases y; simp_all only [Node.mk.injEq]

def root (n k : Nat) : Node := ⟨0, (n+1)*k, n*k⟩

theorem rootSource (hn : 0 < n) (hk : 0 < k) :
    Live n k (root n k) ∧ ∀ x, Live n k x → ¬ Step n k A B x (root n k) := by
  constructor
  · simp only [Live, root, Nat.succ_mul]
    omega
  · intro x hx e
    obtain ⟨hv, _, _, _⟩ := hx
    rcases e with ⟨_, _, e, _⟩ | ⟨_, _, _, e⟩
    · simp only [root] at e
      omega
    · have := band hv (show x.i < k by omega)
      simp only [root] at e
      omega

theorem decrease (level : Nat → Nat)
    (down : ∀ u v, A u v → level v < level u)
    {x y : Node} (h : Step n k A B x y) :
    level y.v < level x.v ∨ (level y.v = level x.v ∧ y.r < x.r) := by
  rcases h with ⟨_, eq, _, _⟩ | ⟨_, _, e, _⟩
  · rw [eq]
    omega
  · exact Or.inl (down _ _ e)

-- okA, okB refer to the respective fixed output labels.
theorem sinks (okA okB : Nat → Prop)
    (ca : ∀ v, v < n → (¬ ∃ u, u < n ∧ A v u) → okA v)
    (cb : ∀ i, i ≤ k → (¬ ∃ j, j < k ∧ B i j) → okB i)
    (x : Node) (hx : Live n k x)
    (sink : ∀ y, Live n k y → ¬ Step n k A B x y) :
    (x.r = k ∧ okA x.v) ∨ (k < x.r ∧ x.i ≤ k ∧ okB x.i) := by
  obtain ⟨hv, _, _, _⟩ := hx
  by_cases hr : x.r = k
  · refine Or.inl ⟨hr, ca _ hv ?_⟩
    rintro ⟨u, hu, h⟩
    apply sink ⟨u, (n+1)*k, x.v*k+x.i⟩
    · have := band hv (show x.i < k by omega)
      simp only [Live]
      rw [Nat.succ_mul]
      omega
    · exact Or.inr ⟨hr, rfl, h, rfl⟩
  · have hrow : ∀ j, j < x.r-1 → ¬ Shrink k B x.i j := by
      intro j hj e
      apply sink ⟨x.v, x.r-1, j⟩
      · simp only [Live]
        omega
      · exact Or.inl ⟨by omega, rfl, by simp only; omega, e⟩
    have hi : x.i ≤ k := by
      apply Nat.le_of_not_gt
      intro he
      exact hrow (x.i-1) (by omega) (Or.inr ⟨by omega, by omega⟩)
    refine Or.inr ⟨by omega, hi, cb _ hi ?_⟩
    rintro ⟨j, hj, h⟩
    exact hrow j (by omega) (Or.inl ⟨hi, hj, h⟩)

#print axioms Rows.uniqueNext
#print axioms Rows.uniquePrior
#print axioms Rows.rootSource
#print axioms Rows.decrease
#print axioms Rows.sinks

end Rows
