import Std

/- Use the outside coordinates for I and a list l of their active
   positions without repetition. The inside coordinates remain fixed
   in the positive branch U throughout each assertion. -/
namespace TwoCopies
variable {I : Type}
abbrev Word (I : Type) := I → Prop
def sub (x y : Word I) := ∀ i, x i → y i
def apart (x y : Word I) := ∀ i, x i → y i → False

theorem noContainment (s r w p left right : Word I)
    (enabled : sub left s) (zero : apart right p)
    (fixed : sub r p) (vary : sub w p)
    (cross : ∃ i, left i ∧ right i) :
    ¬sub (fun i => s i ∧ ¬r i) (fun i => w i ∧ ¬r i) := by
  intro h
  obtain ⟨i,a,b⟩ := cross
  apply zero i b
  by_cases hit : r i
  · exact fixed i hit
  exact vary i (h i ⟨enabled i a,hit⟩).1

variable {C : Type} [DecidableEq C]

def count (l : List C) (p : List C) := (l.filter fun c => decide (c ∈ p)).length

theorem distinct (l p : List C) (unique : l.Nodup) : count l p ≤ p.length := by
  induction l generalizing p with
  | nil => simp [count]
  | cons x l ih =>
    obtain ⟨hx,hl⟩ := List.nodup_cons.mp unique
    by_cases hp : x ∈ p
    · have recu := ih (p.erase x) hl
      have eq : count l (p.erase x) = count l p := by
        unfold count
        congr 1
        apply List.filter_congr
        intro y hy
        have ne : y ≠ x := by intro e; exact hx (e ▸ hy)
        simp [List.mem_erase_of_ne ne]
      rw [eq,List.length_erase_of_mem hp] at recu
      have pos : p.length ≠ 0 := by
        intro h
        simp [List.length_eq_zero_iff.mp h] at hp
      simp only [count,List.filter_cons,decide_eq_true_eq,if_pos hp,List.length_cons]
      unfold count at recu
      omega
    · simpa [count,hp] using ih p hl

theorem losses {l t : List C} (p : List C) (sublist : l.Sublist t) :
    count t p + l.length ≤ count l p + t.length := by
  induction sublist with
  | slnil => simp
  | cons x _ ih =>
    simp only [count,List.filter_cons,List.length_cons] at ih ⊢
    split <;> (try simp only [List.length_cons]) <;> omega
  | cons₂ x _ ih =>
    simp only [count,List.filter_cons,List.length_cons] at ih ⊢
    split <;> (try simp only [List.length_cons]) <;> omega

theorem dense (p picked all : List C) (a j t inside : Nat)
    (bounded : inside + all.length ≤ a+j)
    (chosen : picked.Sublist all) (many : picked.length = t+j)
    (good : picked.Nodup) (small : p.length ≤ t) :
    inside + count all p ≤ a := by
  have := distinct picked p good
  have := losses p chosen
  omega

def keep (l : List I) (h : I → C) (p : List C) : Word I :=
  fun i => i ∈ l ∧ h i ∈ p

def mate (l : List I) (h : I → C) (p : List C) : Word I :=
  fun i => h i ∉ p ∨ ∃ k ∈ l, k ≠ i ∧ h k = h i

def occ (l : List I) (h : I → C) (p : List C) :=
  ∀ c ∈ p, ∃ i ∈ l, h i = c

theorem rails (l : List I) (h : I → C) (p : List C) (ok : occ l h p) :
    sub (fun i => ¬keep l h p i) (mate l h p) := by
  intro i absent
  by_cases sel : h i ∈ p
  · obtain ⟨k,hk,e⟩ := ok _ sel
    exact Or.inr ⟨k,hk,fun eq => absent ⟨eq ▸ hk,sel⟩,e⟩
  exact Or.inl sel

theorem accurate (l : List I) (h : I → C) (p : List C) (ok : occ l h p)
    (inject : ∀ i ∈ l, ∀ k ∈ l, h i = h k → i = k) :
    mate l h p = (fun i => ¬keep l h p i) := by
  funext i
  apply propext
  refine ⟨?_,rails l h p ok i⟩
  rintro (none | ⟨k,hk,diff,e⟩) on
  · exact none on.2
  exact diff (inject k hk i on.1 e)

variable (l : List I) (u d : Word I → Prop) (dual : Word I → Word I → Prop)
  (family : (I → C) → Prop) (t : Nat)

def pass := ∀ h, family h → ∃ p : List C,
  p.length ≤ t ∧ occ l h p ∧ u (keep l h p) ∧ dual (keep l h p) (mate l h p)

theorem trueSide (narrow : l.length ≤ t)
    (hit : u (fun i => i ∈ l)) (answer : d (fun i => i ∈ l))
    (extend : ∀ x y, d x → sub (fun i => ¬x i) y → dual x y) :
    pass l u dual family t := by
  intro h _
  have ok : occ l h (l.map h) := fun _ mem => List.mem_map.mp mem
  have eq : keep l h (l.map h) = (fun i => i ∈ l) := by
    funext i
    exact propext ⟨And.left,fun on => ⟨on,List.mem_map.mpr ⟨i,on,rfl⟩⟩⟩
  refine ⟨l.map h,by simpa using narrow,ok,eq.symm ▸ hit,?_⟩
  exact extend _ _ (by rw [eq]; exact answer) (rails l h _ ok)

omit [DecidableEq C] in
theorem mapDistinct (h : I → C) (uniq : l.Nodup)
    (inject : ∀ i ∈ l, ∀ k ∈ l, h i = h k → i = k) : (l.map h).Nodup := by
  induction l with
  | nil => simp
  | cons i l ih =>
    obtain ⟨out,tail⟩ := List.nodup_cons.mp uniq
    apply List.nodup_cons.mpr
    constructor
    · intro mem
      obtain ⟨k,hk,eq⟩ := List.mem_map.mp mem
      exact out ((inject k (by simp [hk]) i (by simp) eq) ▸ hk)
    exact ih tail (fun j hj k hk => inject j (by simp [hj]) k (by simp [hk]))

theorem sparseFalse (uniq : l.Nodup)
    (good : ∃ h, family h ∧ ∀ i ∈ l, ∀ k ∈ l, h i = h k → i = k)
    (reject : ∀ h : I → C, ∀ p, count (l.map h) p ≤ t → ¬ d (keep l h p))
    (actual : ∀ x, dual x (fun i => ¬x i) → d x) :
    ¬pass l u dual family t := by
  intro success
  obtain ⟨h,mem,inj⟩ := good
  obtain ⟨p,len,ok,_,accepted⟩ := success h mem
  rw [accurate _ _ _ ok inj] at accepted
  exact reject h p (Nat.le_trans (distinct _ _ (mapDistinct l h uniq inj)) len) (actual _ accepted)

theorem denseFalse (a j inside : Nat)
    (bounded : inside + l.length ≤ a+j)
    (good : ∃ h, family h ∧ ∃ colors : List C, colors.Sublist (l.map h) ∧
      colors.length = t+j ∧ colors.Nodup)
    (reject : ∀ h : I → C, ∀ p, inside + count (l.map h) p ≤ a → ¬ u (keep l h p)) :
    ¬pass l u dual family t := by
  intro success
  obtain ⟨h,mem,colors,picked,many,uniq⟩ := good
  obtain ⟨p,len,_,accepted,_⟩ := success h mem
  exact reject h p (dense p colors (l.map h) a j t inside
    (by simpa using bounded) picked many uniq len) accepted

#print axioms noContainment
#print axioms distinct
#print axioms losses
#print axioms dense
#print axioms rails
#print axioms accurate
#print axioms trueSide
#print axioms mapDistinct
#print axioms sparseFalse
#print axioms denseFalse
end TwoCopies
