import Std

/- Post-marker steps include holds, same-symbol writes and restorations.
   Edge k connects k-1 and k. Block endpoints are included. -/
namespace EditBlocks

structure Block where
  lo : Int
  hi : Int
  ordered : lo ≤ hi

structure Step where
  src : Int
  dst : Int
  old : Nat
  new : Nat
  before : Nat
  after : Nat

def covers (z : Int) (b : Block) : Bool := decide (b.lo ≤ z ∧ z ≤ b.hi)

def separate (bs : List Block) : Prop :=
  ∀ z, (bs.filter (covers z)).length ≤ 1

def crosses (k : Int) (e : Step) : Bool :=
  decide ((e.src = k-1 ∧ e.dst = k) ∨ (e.src = k ∧ e.dst = k-1))

def changes (b : Block) (e : Step) : Bool :=
  covers e.src b && decide (e.old ≠ e.new)

def paid (cut arrival : Int → Nat) (u : Nat) (xs : List Step) (b : Block) : Prop :=
  (∃ z, covers z b ∧ arrival z ≠ cut z) ∧
  (∃ e ∈ xs, changes b e) ∧
  ∀ k, b.lo ≤ k → k ≤ b.hi+1 → u ≤ (xs.filter (crosses k)).length

private theorem union_bound {α : Type} (bs : List α) (p f g h : α → Bool)
    (sub : ∀ b, p b → f b ∨ g b ∨ h b) :
    (bs.filter p).length ≤ (bs.filter f).length + (bs.filter g).length +
      (bs.filter h).length := by
  induction bs with
  | nil => simp
  | cons b bs ih =>
    have inc := sub b
    simp only [List.filter_cons]
    cases a : p b <;> cases x : f b <;> cases y : g b <;> cases z : h b <;>
      simp [a, x, y, z] at inc ⊢ <;> omega

/-- A step can complete claims only in blocks containing one of its ends.
    This covers a simultaneous write and a crossing of a shared boundary. -/
theorem jump (bs : List Block) (disj : separate bs) (cut a : Int → Nat)
    (u : Nat) (xs : List Step) (e : Step) (before after : Block → Bool)
    (pb : ∀ b, before b = true ↔ paid cut a u xs b)
    (pa : ∀ b, after b = true ↔ paid cut a u (xs ++ [e]) b) :
    (bs.filter after).length ≤ (bs.filter before).length + 2 := by
  have sub : ∀ b, after b → before b ∨ covers e.src b ∨ covers e.dst b := by
    intro b hb
    by_cases x : covers e.src b = true
    · exact Or.inr (Or.inl x)
    by_cases y : covers e.dst b = true
    · exact Or.inr (Or.inr y)
    left
    apply (pb b).mpr
    obtain ⟨marker, ⟨w, hw, edit⟩, edges⟩ := (pa b).mp hb
    refine ⟨marker, ⟨w, ?_, edit⟩, ?_⟩
    · rcases List.mem_append.mp hw with inXs | last
      · exact inXs
      · have eq : w = e := by simpa using last
        subst w
        exact False.elim (x (Bool.and_eq_true_iff.mp edit).1)
    · intro k l r
      have off : crosses k e = false := by
        have nonempty := b.ordered
        simp only [covers, decide_eq_true_eq] at x y
        simp only [crosses, decide_eq_false_iff_not]
        omega
      simpa [List.filter_append, off] using edges k l r
  have bd := union_bound bs after before (covers e.src) (covers e.dst) sub
  have left := disj e.src
  have right := disj e.dst
  omega

/-- Equality of full departures on a tile suffices for all three witnesses
    once the block and its immediate neighbors lie in that tile. -/
theorem paired (cut a b : Int → Nat) (x y : List Step)
    (u : Nat) (J : Block) (safe : Step → Bool)
    (ok : paid cut a u x J)
    (marker : ∀ z, covers z J → a z = b z)
    (halo : ∀ e, J.lo-1 ≤ e.src → e.src ≤ J.hi+1 → safe e)
    (same : x.filter safe = y.filter safe) :
    (∃ z, covers z J ∧ a z = b z ∧ a z ≠ cut z) ∧
    (∃ e ∈ x, e ∈ y ∧ covers e.src J ∧ e.old ≠ e.new) ∧
    ∀ k, J.lo ≤ k → k ≤ J.hi+1 →
      x.filter (crosses k) = y.filter (crosses k) ∧ u ≤ (y.filter (crosses k)).length := by
  obtain ⟨⟨z, hz, diff⟩, ⟨e, src, changed⟩, charged⟩ := ok
  obtain ⟨here, real⟩ := Bool.and_eq_true_iff.mp changed
  refine ⟨⟨z, hz, marker z hz, diff⟩, ⟨e, src, ?_, here, of_decide_eq_true real⟩, ?_⟩
  · have loc := of_decide_eq_true here
    have mem : e ∈ x.filter safe := List.mem_filter.mpr ⟨src, halo e (by omega) (by omega)⟩
    rw [same] at mem
    exact (List.mem_filter.mp mem).1
  · intro k l r
    have trim (zs : List Step) : (zs.filter safe).filter (crosses k) = zs.filter (crosses k) := by
      rw [List.filter_filter]
      apply List.filter_congr
      intro m _
      cases h : crosses k m with
      | false => simp
      | true =>
        simp only [crosses, decide_eq_true_eq] at h
        simp [halo m (by omega) (by omega)]
    have eq : x.filter (crosses k) = y.filter (crosses k) := by
      rw [← trim x, same, trim y]
    exact ⟨eq, eq ▸ charged k l r⟩

private def mass (bs : List Block) (xs : List Step) :=
  (bs.map fun b => (xs.filter (crosses b.lo)).length).sum

private theorem lower (bs : List Block) (xs : List Step) (u : Nat)
    (freq : ∀ b ∈ bs, u ≤ (xs.filter (crosses b.lo)).length) :
    bs.length * u ≤ mass bs xs := by
  unfold mass
  induction bs with
  | nil => simp
  | cons b bs ih =>
    have first := freq b (by simp)
    have tail := ih (fun x hx => freq x (List.mem_cons_of_mem b hx))
    simp only [List.length_cons, Nat.add_mul, Nat.one_mul, List.map_cons, List.sum_cons]
    omega

private theorem step_bound (bs : List Block) (xs : List Step) (e : Step) :
    mass bs (e :: xs) ≤ mass bs xs + (bs.filter (covers (max e.src e.dst))).length := by
  unfold mass
  induction bs with
  | nil => simp
  | cons b bs ih =>
    have touch : crosses b.lo e → covers (max e.src e.dst) b := by
      have valid := b.ordered
      simp only [crosses, covers, decide_eq_true_eq]
      omega
    simp only [List.map_cons, List.sum_cons, List.filter_cons] at ih ⊢
    cases x : crosses b.lo e <;> cases y : covers (max e.src e.dst) b <;>
      simp [x, y] at touch ⊢ <;> omega

/-- Charge only the left bounding edge of each disjoint block. Adjacent
    blocks need not pay twice on a shared edge. Holds supply no unit move. -/
theorem movements (bs : List Block) (xs : List Step) (u : Nat)
    (disj : separate bs)
    (freq : ∀ b ∈ bs, u ≤ (xs.filter (crosses b.lo)).length) :
    bs.length * u ≤ (xs.filter fun e => decide (e.src ≠ e.dst)).length := by
  refine Nat.le_trans (lower bs xs u freq) ?_
  clear freq
  induction xs with
  | nil =>
    clear disj
    have zero : mass bs [] = 0 := by
      unfold mass
      induction bs with
      | nil => simp
      | cons b bs ih => simpa using ih
    simp [zero]
  | cons e xs ih =>
    by_cases stay : e.src = e.dst
    · have same : mass bs (e::xs) = mass bs xs := by
        unfold mass
        apply congrArg List.sum
        apply List.map_congr_left
        intro b _
        have off : crosses b.lo e = false := by
          simp only [crosses, decide_eq_false_iff_not]
          omega
        simp [off]
      rw [same, List.filter_cons, if_neg (by simpa)]
      exact ih
    · have one := disj (max e.src e.dst)
      have bound := step_bound bs xs e
      rw [List.filter_cons, if_pos (by simpa), List.length_cons]
      omega

#print axioms jump
#print axioms paired
#print axioms movements

end EditBlocks
