import Coset

/-! Induct over both kinds of queries. The prefix can already have seen
h directions and some rows. Only count answers outside its current span. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t r h n q : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]
variable {P : Cuts t E} {ok : Rule t E}
variable {S : Submodule K E} {T : Finset (Fin t)} {A : Input t E → Prop}

def cost (t r : ℕ) : ℕ → ℕ → ℝ
  | 0, h => (3/4)^(t-r-h-1)
  | n+1, h => 2^h * (3/4)^(t-r-h-1) + cost t r n (h+1)

omit [Finite E] in
theorem after_row (stable : Stable P S T A) (i : Fin t) (u : E →ₗ[K] Pair) :
    Stable P S (insert i T) (fun x => A x ∧ x i = u) := by
  intro y zero kills x
  have stay := stable y (fun j hj => zero j (mem_insert_of_mem hj)) kills x
  simp only [Pi.add_apply,zero i (mem_insert_self _ _),add_zero,stay]

omit [Finite E] in
theorem after_view (stable : Stable P S T A) (v : E) (u : Fin t → Pair) :
    Stable P (enlarge S v) T (fun x => A x ∧ reply P v x = u) := by
  intro y zero kills x
  have stay := stable y zero
    (fun i z hz => kills i z ((le_sup_left : S ≤ enlarge S v) hz)) x
  have mem : v ∈ enlarge S v :=
    (le_sup_right : Submodule.span K {v} ≤ enlarge S v) (Submodule.mem_span_singleton_self _)
  have eq : reply P v (x+y) = reply P v x := by
    funext i
    simp [reply,kills i v mem]
  simp only [stay,eq]

def outside (P : Cuts t E) (ok : Rule t E) (S : Submodule K E) (d : Input t E → E)
    (x : Input t E) := d x ∉ S ∧ Valid P ok x (d x)

theorem tree_bound (sep : Separate P) (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (tree : Tree P E n q) (stable : Stable P S T A)
    (dim : finrank K S ≤ h) (rows : T.card + q ≤ r) :
    mass (fun x => A x ∧ outside P ok S (output tree) x) ≤ cost t r n h * mass A := by
  induction tree generalizing S T A h with
  | @leaf n q v =>
    have last : ∀ m h : ℕ, (3/4:ℝ)^(t-r-h-1) ≤ cost t r m h := by
      intro m
      induction m with
      | zero => intro h; rw [cost]
      | succ m ih =>
        intro h
        rw [cost]
        apply le_add_of_nonneg_of_le (by positivity)
        exact le_trans (pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)) (ih (h+1))
    by_cases hv : v ∈ S
    · have z : 0 ≤ cost t r n h := le_trans (by positivity) (last n h)
      simpa [mass,bit,outside,output,hv] using mul_nonneg z (mass_nonneg A)
    have same : (fun x => A x ∧ outside P ok S (output (P := P) (.leaf (a := n) (q := q) v)) x) =
        (fun x => A x ∧ Valid P ok x v) := by funext x; simp [outside,output,hv]
    rw [same]
    exact (fresh sep miss stable (show T.card ≤ r by omega) dim hv).trans
      (mul_le_mul_of_nonneg_right (last n h) (mass_nonneg _))
  | @row n q i next ih =>
    letI : Finite (E →ₗ[K] Pair) := Finite.of_injective
      (fun f : E →ₗ[K] Pair => (f : E → Pair)) (fun _ _ e => LinearMap.ext (congrFun e))
    simp only [outside,output]
    refine @partition_bound (Input t E) (E →ₗ[K] Pair) (Fintype.ofFinite _) _ A (fun x => x i)
      (fun u => outside P ok S (output (next u))) _ ?_
    intro u
    exact ih u (after_row stable i u) dim (by have := card_insert_le i T; omega)
  | @observe n q v next ih =>
    let d := output (Tree.observe v next)
    let B (x) := A x ∧ d x ∉ S ∧ d x ∈ enlarge S v ∧ Valid P ok x (d x)
    let C (x) := A x ∧ outside P ok (enlarge S v) d x
    have cases' : mass (fun x => A x ∧ outside P ok S d x) ≤ mass B + mass C := by
      apply mass_two
      rintro x ⟨hx,old,good⟩
      by_cases hv : d x ∈ enlarge S v
      · exact Or.inl ⟨hx,old,hv,good⟩
      exact Or.inr ⟨hx,hv,good⟩
    rw [cost,add_mul]
    refine cases'.trans (add_le_add (new_coset sep miss stable (by omega) dim v d) ?_)
    refine partition_bound A (reply P v)
      (fun u => outside P ok (enlarge S v) (output (next u))) _ ?_
    intro u
    exact ih u (after_view stable v u) ((dim_le S v).trans (Nat.add_le_add_right dim 1)) rows

#print axioms NameBits.tree_bound
end
end NameBits
