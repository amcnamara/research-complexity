import Std.Tactic

/- Finite deterministic part of the sparse comparison. The same positive
   and negative inputs are supplied to all edge predicates. -/
namespace UnionEdges

variable {α β E : Type}

theorem length_cover (xs ys : List β) (nd : xs.Nodup)
    (sub : ∀ x ∈ xs, x ∈ ys) : xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    obtain ⟨fresh, rest⟩ := List.nodup_cons.mp nd
    have mem := sub x (by simp)
    have prev : xs.length ≤ (ys.erase x).length := by
      apply ih _ rest
      intro z hz
      have ne : z ≠ x := fun eq => fresh (eq ▸ hz)
      exact (List.mem_erase_of_ne ne).mpr (sub z (List.mem_cons_of_mem x hz))
    rw [List.length_erase_of_mem mem] at prev
    have pos : 0 < ys.length := List.length_pos_of_mem mem
    rw [List.length_cons]
    omega

/- For a fixed pivot and target, every source/forbidden pair rules out
   at most one multiplier. An impossible pair can name any multiplier. -/
theorem avoid (S H : List α) (good : List β) (f : β → α → α) (bad : α → α → β)
    (one : ∀ x ∈ S, ∀ y ∈ H, ∀ s ∈ good, f s x = y → bad x y = s)
    (nd : good.Nodup) (many : S.length * H.length < good.length) :
    ∃ s ∈ good, ∀ x ∈ S, f s x ∉ H := by
  classical
  let list := S.flatMap (fun x => H.map (bad x))
  have len : list.length = S.length * H.length := by
    unfold list
    clear one many
    induction S with
    | nil => simp
    | cons x xs ih => simp [List.flatMap_cons, ih, Nat.succ_mul, Nat.add_comm]
  apply Classical.byContradiction
  intro none
  have sub : ∀ s ∈ good, s ∈ list := by
    intro s hs
    apply Classical.byContradiction
    intro out
    apply none
    refine ⟨s, hs, ?_⟩
    intro x hx hit
    apply out
    apply List.mem_flatMap.mpr
    exact ⟨x, hx, List.mem_map.mpr ⟨f s x, hit, one x hx _ hit s hs rfl⟩⟩
  have bound := length_cover good list nd sub
  omega

abbrev Mask (α : Type) := α → Prop
abbrev Terms (α : Type) := List α → Prop

def contained (X : Mask α) (T : List α) : Prop := ∀ x ∈ T, X x

def accepts (F : Terms α) (X : Mask α) : Prop := ∃ T, F T ∧ contained X T

/- Only terms in the isolated word can be contained in P. The marks are
   per edge, not per term. The length cutoff u separates two exclusions. -/
theorem carry {P N I H : Mask α} {lost mark : α} {u : Nat} {F : Terms α}
    (isolated : ∀ x, P x → I x) (loss : ∀ x, P x → x = lost ∨ N x)
    (excluded : ∀ x, H x → ¬ P x)
    (singleton : ∀ x, F [x] → F [mark])
    (hit : F [lost] → N mark)
    (short : ∀ T, F T → contained I T → lost ∈ T →
      2 ≤ T.length → T.length ≤ u → ∃ x ∈ T, H x)
    (long : ∀ T, F T → contained I T → u < T.length → ¬ contained P T)
    (onP : accepts F P) : accepts F N := by
  obtain ⟨T, member, onT⟩ := onP
  have internal : contained I T := fun x hx => isolated x (onT x hx)
  by_cases inc : lost ∈ T
  · have le : T.length ≤ u :=
      Nat.le_of_not_gt (fun gt => long T member internal gt onT)
    have tiny : T.length < 2 := by
      apply Nat.lt_of_not_ge
      intro ge
      obtain ⟨x, hx, inH⟩ := short T member internal inc ge le
      exact excluded x inH (onT x hx)
    have eq : T = [lost] := by
      cases T with
      | nil => simp at inc
      | cons x xs =>
        cases xs with
        | nil =>
          have hx : lost = x := by simpa using inc
          exact hx ▸ rfl
        | cons y ys =>
          simp at tiny
          omega
    rw [eq] at member
    refine ⟨[mark], singleton lost member, ?_⟩
    intro x hx
    have eqm : x = mark := by simpa using hx
    exact eqm.symm ▸ hit member
  · refine ⟨T, member, ?_⟩
    intro x hx
    exact (loss x (onT x hx)).resolve_left (fun eq => inc (eq ▸ hx))

/- The ordered part can be constantly false in the bounded union theorem.
   In the shared-list variant supply its preservation by an ordered swap.
   The separate first disjunct handles edges guaranteed on N. -/
def edge (base : E → Mask α → Prop) (terms : E → Terms α)
    (X : Mask α) (e : E) : Prop := base e X ∨ accepts (terms e) X

def passes (cliques : Mask E → Prop) (g : Mask E) : Prop :=
  ∃ C, cliques C ∧ ∀ e, C e → g e

theorem preserve {P N I H : Mask α} {lost : α} {u : Nat}
    {cliques : Mask E → Prop} {base : E → Mask α → Prop}
    {terms : E → Terms α} {mark : E → α}
    (isolated : ∀ x, P x → I x) (loss : ∀ x, P x → x = lost ∨ N x)
    (excluded : ∀ x, H x → ¬ P x)
    (plan : ∀ C, cliques C → (∀ e, C e → edge base terms P e) →
      ∀ e, C e → edge base terms N e ∨ (
        (base e P → base e N) ∧
        (∀ x, terms e [x] → terms e [mark e]) ∧
        (terms e [lost] → N (mark e)) ∧
        (∀ T, terms e T → contained I T → lost ∈ T →
          2 ≤ T.length → T.length ≤ u → ∃ x ∈ T, H x) ∧
        (∀ T, terms e T → contained I T → u < T.length → ¬ contained P T)))
    (win : passes cliques (edge base terms P)) :
    passes cliques (edge base terms N) := by
  obtain ⟨C, hc, present⟩ := win
  refine ⟨C, hc, ?_⟩
  intro e he
  rcases plan C hc present e he with guaranteed | ⟨shift, single, gain, block, absent⟩
  · exact guaranteed
  rcases present e he with ordered | witness
  · exact Or.inl (shift ordered)
  exact Or.inr (carry isolated loss excluded single gain block absent witness)

#print axioms length_cover
#print axioms avoid
#print axioms carry
#print axioms preserve
end UnionEdges
